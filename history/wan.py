"""Make the AI video clips of a video (story.SHOTS) on free Hugging Face GPUs (ZeroGPU), with our HF token.

Each shot: a first frame from FLUX.1-schnell, then a 5-second Wan 2.2 image-to-video clip from that frame.
Both are kept in history/wan_cache/<VIDEO>/ (NN.png, NN.mp4), so a shot is never made twice.
The free account gets a few GPU minutes a day: when the quota runs out this stops cleanly and the next
run (the workflow runs every few hours) carries on. Exit code 0 always; status.json says how many are left.
"""
import json, os, shutil, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import story  # noqa: E402

TOK = os.environ.get("HF_TOKEN")
IMG_SPACE = "black-forest-labs/FLUX.1-schnell"
VID_SPACE = os.environ.get("WAN_SPACE", "zerogpu-aoti/wan2-2-fp8da-aoti-faster")
DIR = HERE / "wan_cache" / story.VIDEO
NEG = ("cartoon, anime, illustration, painting, text, watermark, logo, subtitles, blurry, low quality, deformed hands, "
       "extra fingers, extra limbs, distorted face, static image, frozen, jitter")
_clients = {}


def log(m):
    print(m, flush=True)


def client(space):
    from gradio_client import Client
    if space not in _clients:
        try:
            _clients[space] = Client(space, token=TOK, verbose=False)
        except TypeError:
            _clients[space] = Client(space, hf_token=TOK, verbose=False)
    return _clients[space]


def path_of(r):
    if isinstance(r, (list, tuple)):
        r = r[0]
    if isinstance(r, dict):
        r = r.get("video") or r.get("path") or r.get("value")
    if isinstance(r, dict):
        r = r.get("path")
    return r


def quota_hit(e):
    s = str(e).lower()
    return "quota" in s or ("exceeded" in s and "gpu" in s) or "run out" in s


IMG = getattr(story, "IMG", "schnell")   # "dev": sharper FLUX.1-dev pictures (videos 31+)


def make_image(k, desc):
    out = DIR / f"{k:02d}.png"
    if out.exists():
        return out
    prompt = f"{story.STYLE}. {desc}"
    if IMG == "dev":
        r = client("black-forest-labs/FLUX.1-dev").predict(prompt, 1000 + k, False, 768, 1344, 3.5, 24, api_name="/infer")
    else:
        r = client(IMG_SPACE).predict(prompt=prompt, seed=1000 + k, randomize_seed=False, width=576, height=1024,
                                      num_inference_steps=4, api_name="/infer")
    from PIL import Image
    Image.open(path_of(r)).convert("RGB").save(out)
    log(f"  picture {out.name}")
    return out


def make_clip(k, img, motion, desc):
    from gradio_client import handle_file
    out = DIR / f"{k:02d}.mp4"
    if out.exists():
        return out
    prompt = f"{motion}. {desc}. Cinematic, realistic, smooth natural motion."
    r = client(VID_SPACE).predict(handle_file(str(img)), prompt, 4, NEG, 5.0, 1, 1, 42 + k, False,
                                  api_name="/generate_video")
    shutil.copy(path_of(r), out)
    log(f"  clip {out.name} ({out.stat().st_size // 1024} KB)")
    return out


def done(k):
    """A still shot (no motion) only needs its picture; build_wan.py moves the camera over it."""
    return (DIR / f"{k:02d}.mp4").exists() or (not story.SHOTS[k][2] and (DIR / f"{k:02d}.png").exists())


def main():
    DIR.mkdir(parents=True, exist_ok=True)
    shots = story.SHOTS
    stopped = ""
    for k, (lines, desc, motion) in enumerate(shots):
        if done(k):
            continue
        log(f"Shot {k + 1}/{len(shots)}: lines {lines}")
        for attempt in (1, 2):
            t = time.time()
            try:
                img = make_image(k, desc)
                if motion:
                    make_clip(k, img, motion, desc)
                log(f"  done in {time.time() - t:.0f}s")
                break
            except Exception as e:  # noqa: BLE001
                log(f"  failed ({type(e).__name__}): {str(e)[:300]}")
                if quota_hit(e):
                    stopped = "free GPU quota used up for today"
                    break
                time.sleep(20)
        if stopped:
            break
    left = [k for k in range(len(shots)) if not done(k)]
    status = {"video": story.VIDEO, "shots": len(shots), "left": left, "note": stopped,
              "at": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}
    (DIR / "status.json").write_text(json.dumps(status, indent=1) + "\n")
    log(f"Clips ready: {len(shots) - len(left)}/{len(shots)}" + (f" - stopped: {stopped}" if stopped else ""))
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a") as f:
            f.write(f"ready={'1' if not left else '0'}\n")


if __name__ == "__main__":
    main()
