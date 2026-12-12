# Runs on Kaggle's free GPU. Wan 2.2 TI2V-5B (the Wan 2.2 model that fits a 16 GB card) image-to-video,
# for shots of an Ek Tha Bharat video, from the same first frames and prompts as history/wan.py.
# SHOTS_JSON is filled in by the GitHub workflow. Everything is logged to log.txt.
import json, os, subprocess, sys, time, traceback, urllib.request
T0 = time.time()
LOG = open("/kaggle/working/log.txt", "w")
def log(*a):
    s = f"[{time.time()-T0:7.0f}s] " + " ".join(str(x) for x in a); print(s, flush=True); LOG.write(s + "\n"); LOG.flush()

SHOTS = json.loads(r'''SHOTS_JSON''')
try:
    log("GPU:", subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip())
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "diffusers", "transformers", "accelerate", "ftfy", "imageio-ffmpeg"], check=True)
    import torch
    from diffusers import AutoencoderKLWan
    from diffusers.utils import export_to_video
    from PIL import Image
    log("torch", torch.__version__, "cuda", torch.cuda.is_available())
    mid = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"
    dtype = torch.float16  # T4/P100 have no fast bfloat16
    vae = AutoencoderKLWan.from_pretrained(mid, subfolder="vae", torch_dtype=torch.float32)
    try:
        from diffusers import WanImageToVideoPipeline as P
        pipe = P.from_pretrained(mid, vae=vae, torch_dtype=dtype); kind = "WanImageToVideoPipeline"
    except Exception as e:
        log("I2V pipeline class failed:", repr(e)[:300])
        from diffusers import WanPipeline as P
        pipe = P.from_pretrained(mid, vae=vae, torch_dtype=dtype); kind = "WanPipeline"
    pipe.enable_model_cpu_offload()
    try:
        pipe.vae.enable_tiling()
    except Exception:
        pass
    log("loaded", kind)
    H, W, N, FPS = int(os.environ.get("H", 1280)), int(os.environ.get("W", 704)), 121, 24
    for s in SHOTS:
        k = s["k"]
        urllib.request.urlretrieve(s["image_url"], f"/kaggle/working/{k:02d}.png")
        img = Image.open(f"/kaggle/working/{k:02d}.png").convert("RGB").resize((W, H))
        t = time.time()
        try:
            out = pipe(image=img, prompt=s["prompt"], negative_prompt=s["neg"], height=H, width=W, num_frames=N,
                       num_inference_steps=int(s.get("steps", 30)), guidance_scale=5.0,
                       generator=torch.Generator("cpu").manual_seed(42 + k)).frames[0]
            export_to_video(out, f"/kaggle/working/kaggle-shot-{k + 1}.mp4", fps=FPS)
            log(f"shot {k + 1}: {W}x{H} {N} frames @ {FPS} fps in {time.time() - t:.0f}s")
        except Exception:
            log(f"shot {k + 1} FAILED after {time.time() - t:.0f}s:\n" + traceback.format_exc()[-1500:])
        torch.cuda.empty_cache()
except Exception:
    log("FAILED:\n" + traceback.format_exc()[-2500:])
log("end")
