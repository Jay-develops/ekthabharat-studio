"""Writes kaggle_kernel/ (script + kernel-metadata.json) for the given shots of a video."""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "history"))
os.environ.setdefault("VIDEO", "v30")
import story, wan  # noqa: E402
shots = [int(x) for x in os.environ.get("SHOTS", "3 4").split()]
repo = os.environ.get("GITHUB_REPOSITORY", "Jay-develops/ekthabharat-studio")
data = []
for k in shots:
    lines, desc, motion = story.SHOTS[k]
    data.append({"k": k, "prompt": f"{motion}. {desc}. Cinematic, realistic, smooth natural motion.", "neg": wan.NEG,
                 "steps": int(os.environ.get("STEPS", 30)),
                 "image_url": f"https://raw.githubusercontent.com/{repo}/main/history/wan_cache/{story.VIDEO}/{k:02d}.png"})
src = (ROOT / "tools/kaggle/wan_kernel.py").read_text().replace("SHOTS_JSON", json.dumps(data, ensure_ascii=False))
d = ROOT / "kaggle_kernel"; d.mkdir(exist_ok=True)
(d / "wan_kernel.py").write_text(src)
user = os.environ["KAGGLE_USERNAME"]
(d / "kernel-metadata.json").write_text(json.dumps({
    "id": f"{user}/etb-wan-test", "title": "etb-wan-test", "code_file": "wan_kernel.py", "language": "python",
    "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
    "machine_shape": os.environ.get("MACHINE", "NvidiaTeslaT4"),
    "dataset_sources": [], "competition_sources": [], "kernel_sources": []}, indent=1))
print("kernel for shots", shots)
