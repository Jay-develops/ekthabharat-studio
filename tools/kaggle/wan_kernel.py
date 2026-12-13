# Runs on Kaggle's free GPU. Wan 2.2 TI2V-5B (the Wan 2.2 model that fits a 16 GB card) image-to-video,
# for shots of an Ek Tha Bharat video, from the same first frames and prompts as history/wan.py.
# SHOTS_JSON is filled in by the GitHub workflow. Everything is logged to log.txt.
import json, os, subprocess, sys, time, traceback, urllib.request
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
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
    # The text encoder (umt5-xxl, ~11 GB) and the video model (~10 GB) don't fit one 15 GB T4 together, and
    # cpu offload ran out of memory. Kaggle's "T4 x2" has two cards: text encoder on the second, video model on the first.
    ngpu = torch.cuda.device_count(); log("GPUs:", ngpu)
    TE_DEV = torch.device("cuda:1" if ngpu > 1 else "cpu")
    if TE_DEV.type == "cpu":
        pipe.text_encoder.to(torch.float32)
    pipe.text_encoder.to(TE_DEV)
    pipe.transformer.to("cuda:0"); pipe.vae.to("cuda:0")
    try:
        pipe.vae.enable_tiling()
    except Exception:
        pass
    te = pipe.text_encoder
    log("loaded", kind, "text encoder on", TE_DEV, "| cuda:0 used GB", round(torch.cuda.memory_allocated(0) / 1e9, 1))
    H, W, FPS = 832, 480, 24  # 704x1280 left only 1 GB free on a 15 GB T4; 480x832 is also what the Hugging Face clips use
    for s in SHOTS:
        k = s["k"]
        urllib.request.urlretrieve(s["image_url"], f"/kaggle/working/{k:02d}.png")
        img = Image.open(f"/kaggle/working/{k:02d}.png").convert("RGB").resize((W, H))
        t = time.time()
        try:
            img = img.resize((W, H)); pipe.register_modules(text_encoder=te)
            with torch.no_grad():
                pe, ne = pipe.encode_prompt(prompt=s["prompt"], negative_prompt=s["neg"], do_classifier_free_guidance=True, device=TE_DEV)
            pe, ne = pe.to("cuda:0", dtype), ne.to("cuda:0", dtype)
            pipe.register_modules(text_encoder=None)  # so the pipeline runs on cuda:0
            out = None
            for N in (121, 81):  # 5 s, or 3.4 s if 5 s still runs out of memory
                try:
                    out = pipe(image=img, prompt_embeds=pe, negative_prompt_embeds=ne, height=H, width=W, num_frames=N,
                               num_inference_steps=int(s.get("steps", 30)), guidance_scale=5.0,
                               generator=torch.Generator("cpu").manual_seed(42 + k)).frames[0]
                    break
                except torch.OutOfMemoryError:
                    log(f"shot {k + 1}: out of memory at {N} frames"); torch.cuda.empty_cache()
            if out is None:
                raise RuntimeError("out of memory at every length")
            export_to_video(out, f"/kaggle/working/kaggle-shot-{k + 1}.mp4", fps=FPS)
            log(f"shot {k + 1}: {W}x{H} {N} frames @ {FPS} fps in {time.time() - t:.0f}s")
        except Exception:
            log(f"shot {k + 1} FAILED after {time.time() - t:.0f}s:\n" + traceback.format_exc()[-1500:])
        torch.cuda.empty_cache()
except Exception:
    log("FAILED:\n" + traceback.format_exc()[-2500:])
log("end")
