"""Try free open video models on Hugging Face ZeroGPU Spaces with our HF token.
Writes each clip and a log to out/. Never fails the job on one route's error."""
import os, sys, time, shutil, json, traceback
from pathlib import Path
from gradio_client import Client, handle_file

TOK = os.environ.get("HF_TOKEN")
OUT = Path("out"); OUT.mkdir(exist_ok=True)
log = open(OUT / "log.txt", "w")
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); log.write(s + "\n"); log.flush()

PROMPT = ("Cinematic realistic 3D film shot, vertical. A Maratha warrior in an orange turban and iron armour "
          "rides a black horse at night in heavy rain, raises his fist and shouts, torches and soldiers behind him, "
          "camera slowly pushes in, dramatic lighting, highly detailed")

def save(res, name):
    # gradio returns a path, a dict with 'video', or a tuple
    cand = res
    if isinstance(cand, (list, tuple)): cand = cand[0]
    if isinstance(cand, dict): cand = cand.get("video") or cand.get("path") or cand.get("value")
    if isinstance(cand, dict): cand = cand.get("path")
    dst = OUT / name
    shutil.copy(cand, dst); say("  saved", dst, dst.stat().st_size, "bytes")
    return dst

def route(name, fn):
    say(f"\n=== {name} ===")
    t = time.time()
    try:
        fn()
        say(f"  OK in {time.time()-t:.0f}s")
    except Exception as e:
        say(f"  FAILED after {time.time()-t:.0f}s: {type(e).__name__}: {str(e)[:600]}")

def api(space):
    try:
        c = Client(space, token=TOK, verbose=False)
    except TypeError:
        c = Client(space, hf_token=TOK, verbose=False)
    info = c.view_api(return_format="dict", print_info=False)
    say("  endpoints:", json.dumps({k: [p.get("parameter_name") for p in v.get("parameters", [])]
                                    for k, v in info.get("named_endpoints", {}).items()})[:1500])
    return c

start_img = {}

def flux():
    c = api("black-forest-labs/FLUX.1-schnell")
    r = c.predict(prompt=PROMPT.replace("film shot", "film still"), seed=7, randomize_seed=False,
                  width=576, height=1024, num_inference_steps=4, api_name="/infer")
    p = r[0] if isinstance(r, (list, tuple)) else r
    if isinstance(p, dict): p = p.get("path")
    dst = OUT / "start.webp"; shutil.copy(p, dst); start_img["p"] = str(dst); say("  start image", dst)

def wan14_i2v(prompt=None, name="wan2.2-14B-i2v.mp4"):
    prompt = prompt or PROMPT
    c = api("zerogpu-aoti/wan2-2-fp8da-aoti-faster")
    eps = list(c.view_api(return_format="dict", print_info=False)["named_endpoints"])
    ep = "/generate_video" if "/generate_video" in eps else eps[0]
    r = c.predict(handle_file(start_img["p"]), prompt, 4, "", 5.0, 1, 1, 42, False, api_name=ep)
    save(r, name)

def wan5_t2v():
    c = api("Wan-AI/Wan-2.2-5B")
    say("  (inspect only, call below)")
    eps = c.view_api(return_format="dict", print_info=False)["named_endpoints"]
    ep = next((k for k in eps if "generat" in k), list(eps)[0])
    params = {p["parameter_name"]: p for p in eps[ep]["parameters"]}
    kw = {}
    for n, p in params.items():
        if "prompt" in n and "neg" not in n: kw[n] = PROMPT
        elif "image" in n: kw[n] = None
        elif p.get("parameter_has_default"): kw[n] = p["parameter_default"]
    for n in params:
        if "height" in n: kw[n] = 1280
        if "width" in n: kw[n] = 704
    say("  calling", ep, {k: (str(v)[:40]) for k, v in kw.items()})
    save(c.predict(api_name=ep, **kw), "wan2.2-5B-t2v.mp4")

def ltx():
    c = api("Lightricks/ltx-video-distilled")
    eps = c.view_api(return_format="dict", print_info=False)["named_endpoints"]
    ep = "/image_to_video" if start_img else "/text_to_video"
    params = {p["parameter_name"]: p for p in eps[ep]["parameters"]}
    kw = {}
    for n, p in params.items():
        if n == "prompt": kw[n] = PROMPT
        elif "image" in n: kw[n] = handle_file(start_img["p"]) if start_img else None
        elif "video" in n: kw[n] = None
        elif p.get("parameter_has_default"): kw[n] = p["parameter_default"]
    for n in params:
        if "height" in n: kw[n] = 704
        if "width" in n: kw[n] = 480
        if "duration" in n: kw[n] = 5
        if n == "mode": kw[n] = "image-to-video" if start_img else "text-to-video"
    say("  calling", ep, {k: (str(v)[:40]) for k, v in kw.items()})
    save(c.predict(api_name=ep, **kw), "ltx-distilled-t2v.mp4")

which = sys.argv[1:] or ["flux", "wan14", "wan5", "ltx"]
if "flux" in which: route("FLUX.1-schnell start image (ZeroGPU)", flux)
if "wan14" in which and start_img: route("Wan 2.2 14B image-to-video fast (ZeroGPU)", wan14_i2v)
if "wan5" in which: route("Wan 2.2 5B text-to-video (ZeroGPU)", wan5_t2v)
if "ltx" in which and ("flux" not in which or start_img): route("LTX-Video distilled text-to-video (ZeroGPU)", ltx)
