"""Build a video from its AI clips (history/wan_cache/<VIDEO>/NN.mp4) and the voice (run tts.py first).

Each shot covers its lines; its 5-second clip is slowed (with motion interpolation) or sped up to fit,
upscaled to 1080x1920, then the Hindi captions, the hook banner, the voice and the music are added.
Writes out/final/<FILE_NAME>, out/covers/<VIDEO>.jpg and review/sheet.jpg.
"""
import json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import story  # noqa: E402
import build  # noqa: E402  (fit + mix: voice timing and music, same as the drawn videos)

OUT = HERE / "out"; REVIEW = HERE / "review"; DIR = HERE / "wan_cache" / story.VIDEO
W, H, FPS = 1080, 1920, 30


def run(*a):
    subprocess.run(a, check=True)


def probe(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


MOVES = ["in", "left", "out", "right", "in", "up"]


def still(k, dur, out):
    """A still picture with a quick camera move (push in, pull out or pan), 1080x1920 at 30 fps."""
    n = max(2, int(round(dur * FPS))); z0, z1 = 1.0, 1.16
    mv = (getattr(story, "SHOT_MOVES", {}) or {}).get(k) or MOVES[k % len(MOVES)]
    if mv == "out":
        z0, z1 = z1, z0
    z = f"{z0}+({z1}-{z0})*on/{n}"
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if mv in ("left", "right"):
        z = "1.14"; sgn = "" if mv == "left" else "-"
        cx = f"(iw-iw/zoom)/2{'+' if mv == 'left' else '-'}(iw-iw/zoom)/2*(1-2*on/{n})"
    if mv == "up":
        z = "1.14"; cy = f"(ih-ih/zoom)*(1-on/{n})"
    vf = (f"scale=2160:3840:flags=lanczos,zoompan=z='{z}':x='{cx}':y='{cy}':d={n}:s={W}x{H}:fps={FPS},"
          f"unsharp=5:5:0.5:5:5:0.0,eq=contrast=1.06:saturation=1.1,vignette=PI/5,format=yuv420p")
    run("ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(DIR / f"{k:02d}.png"), "-vf", vf, "-frames:v", str(n),
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", str(out))


def segment(k, dur, out):
    """Clip k fitted to dur seconds, 1080x1920 at 30 fps."""
    src = DIR / f"{k:02d}.mp4"
    if not story.SHOTS[k][2] or not src.exists():
        return still(k, dur, out)
    L = probe(src) - 0.05
    f = dur / L
    if f > 1.03:      # slower: make in-between frames first so the motion stays smooth
        speed = f"minterpolate=fps={int(round(FPS * f)) + 1}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,setpts={f:.4f}*PTS"
    else:             # faster (never more than 1.25x); the rest is trimmed
        speed = f"setpts={max(f, 0.8):.4f}*PTS"
    vf = (f"{speed},fps={FPS},scale=-2:{H}:flags=lanczos,crop={W}:{H},unsharp=5:5:0.7:5:5:0.0,"
          f"eq=contrast=1.04:saturation=1.08,format=yuv420p")
    run("ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf, "-t", f"{dur:.3f}", "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", str(out))


def ts(t):
    t = max(0.0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def chunks(text, n=3):
    words = text.replace("—", " ").split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= n or len(" ".join(cur)) >= 16 or w.endswith(("।", "…", "!", "?", ",")):
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out


FONT_FILE = os.environ.get("CAPTION_FONT_FILE", "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf")


def events(place, real, total):
    """(start, end, kind, text): short word groups timed by their length, plus the hook banner."""
    ev = []
    hook = getattr(story, "HOOK", None)
    if hook:
        ev.append((0.0, min(4.2, total), "hook", hook))
    for i, at in sorted(place, key=lambda x: x[1]):
        parts = chunks(story.LINES[i][1])
        wts = [max(1, len(p.replace(" ", ""))) for p in parts]; tot = sum(wts); t = at
        for p, w in zip(parts, wts):
            d = real[i] * w / tot
            ev.append((t, t + d, "cap", p)); t += d
    return ev


def overlay_video(ev, total, out):
    """Captions drawn with Pillow (raqm shapes Devanagari correctly), as a transparent video to lay over the picture."""
    from PIL import Image, ImageDraw, ImageFont
    f_cap = ImageFont.truetype(FONT_FILE, 84, layout_engine=ImageFont.Layout.RAQM)
    f_h1 = ImageFont.truetype(FONT_FILE, 66, layout_engine=ImageFont.Layout.RAQM)
    f_h2 = ImageFont.truetype(FONT_FILE, 92, layout_engine=ImageFont.Layout.RAQM)
    cut = sorted({0.0, total, *[e[0] for e in ev], *[e[1] for e in ev]})
    cut = [c for c in cut if 0 <= c <= total]
    d = OUT / "capf"; d.mkdir(exist_ok=True)
    cache, rows = {}, []

    def box(dr, y, text, font, fill):
        l, t, r, b = dr.textbbox((0, 0), text, font=font)
        w, h = r - l, b - t; x = (W - w) // 2
        dr.rounded_rectangle((x - 30, y - 18, x + w + 30, y + h + 30), 18, fill=(150, 20, 20, 235))
        dr.text((x - l, y - t + 4), text, font=font, fill=fill)
        return y + h + 48

    for a, b in zip(cut, cut[1:]):
        if b - a < 0.01:
            continue
        on = tuple((k, t if isinstance(t, str) else tuple(t)) for (s0, s1, k, t) in ev if s0 <= a + 1e-3 and s1 >= b - 1e-3)
        if on not in cache:
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
            for k, t in on:
                if k == "hook":
                    y = box(dr, 250, t[0], f_h1, (255, 255, 255, 255)); box(dr, y, t[1], f_h2, (255, 215, 0, 255))
                else:
                    l, tt, r, bb = dr.textbbox((0, 0), t, font=f_cap, stroke_width=7)
                    x = (W - (r - l)) // 2; y = H - 560 - (bb - tt)
                    G = set(getattr(story, "GOLD", [])); P = "।…!?,—\"'"
                    gold = [wd for wd in t.split(" ") if wd.strip(P) in G]
                    if not gold:
                        dr.text((x - l, y - tt), t, font=f_cap, fill=(255, 255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
                    else:   # key words in gold, the rest white, drawn word by word
                        sp = dr.textlength(" ", font=f_cap); cx = x - l
                        for wd in t.split(" "):
                            isg = wd.strip(P) in G
                            dr.text((cx, y - tt), wd, font=f_cap, fill=(255, 205, 40, 255) if isg else (255, 255, 255, 255),
                                    stroke_width=7, stroke_fill=(0, 0, 0, 255))
                            cx += dr.textlength(wd, font=f_cap) + sp
            p = d / f"c{len(cache):03d}.png"; im.save(p); cache[on] = p
        rows.append((cache[on], b - a))
    lst = "".join(f"file '{p}'\nduration {dur:.3f}\n" for p, dur in rows) + f"file '{rows[-1][0]}'\n"
    (OUT / "capf.txt").write_text(lst)
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(OUT / "capf.txt"), "-vf", f"fps={FPS},format=argb",
        "-c:v", "qtrle", str(out))


def main():
    OUT.mkdir(exist_ok=True); REVIEW.mkdir(exist_ok=True)
    (OUT / "final").mkdir(exist_ok=True); (OUT / "covers").mkdir(exist_ok=True)
    scenes, place, clips = build.fit()
    wav, T = build.mix(scenes, place, clips)
    start = dict(place)
    real = {i: len(c) / build.SR for i, c in clips.items()}
    shots = story.SHOTS
    bounds = [0.0] + [start[s[0][0]] - 0.12 for s in shots[1:]] + [T]
    segs = []
    for k in range(len(shots)):
        d = bounds[k + 1] - bounds[k]
        out = OUT / f"seg{k:02d}.mp4"
        segment(k, d, out)
        print(f"  shot {k:2d} {d:5.2f}s", flush=True)
        segs.append(out)
    (OUT / "segs.txt").write_text("".join(f"file '{p.name}'\n" for p in segs))
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(OUT / "segs.txt"), "-c", "copy", str(OUT / "pic.mp4"))
    cap = OUT / "captions.mov"; overlay_video(events(place, real, T), T, cap)
    final = OUT / "final" / story.FILE_NAME
    run("ffmpeg", "-v", "error", "-y", "-i", str(OUT / "pic.mp4"), "-i", str(cap), "-i", str(wav),
        "-filter_complex", "[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest",
        "-movflags", "+faststart", str(final))
    print(f"Final: {final.name} {probe(final):.1f}s (timeline {T:.1f}s) {final.stat().st_size / 1e6:.1f} MB", flush=True)
    # cover: a frame from the cover shot (no captions); review sheet: one frame per line, with captions
    ck = getattr(story, "COVER_SHOT", 0)
    run("ffmpeg", "-v", "error", "-y", "-ss", f"{(bounds[ck] + bounds[ck + 1]) / 2:.2f}", "-i", str(OUT / "pic.mp4"),
        "-frames:v", "1", "-q:v", "2", str(OUT / "covers" / f"{story.VIDEO}.jpg"))
    frames = []
    for i, at in sorted(place, key=lambda x: x[1]):
        f = OUT / f"rv{i:02d}.jpg"
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{at + real[i] / 2:.2f}", "-i", str(final), "-frames:v", "1",
            "-vf", "scale=240:427", str(f))
        frames.append(f)
    from PIL import Image
    cols = 6; rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 240, rows * 427))
    for k, p in enumerate(frames):
        sheet.paste(Image.open(p), ((k % cols) * 240, (k // cols) * 427))
    sheet.save(REVIEW / "sheet.jpg", quality=85)


if __name__ == "__main__":
    main()
