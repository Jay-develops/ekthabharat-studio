# Sample stills for the Nalwa redo, in the look of the two best Ek Tha Bharat Shorts (Santaji, Jaimal Patta).
import os, shutil, json, sys
from gradio_client import Client
HERO = ("Hari Singh Nalwa, a tall powerful Sikh general in his forties with a long thick black beard, dark blue dastar "
        "turban with a steel chakram, steel chainmail over a saffron tunic")
LOOK = ("cinematic film still, photorealistic, dramatic lighting, shallow depth of field, rich colour grade, "
        "highly detailed faces, vertical 9:16 composition")
SHOTS = {
 "1-hook-dawn": f"dawn over a stone fort at the mouth of the Khyber pass, thousands of Afghan horsemen halted below in mist, "
               f"looking up in fear at the rampart where a lone saffron Sikh flag flies and a silhouetted figure stands, {LOOK}",
 "2-sickbed-rise": f"inside a dim stone fort room lit by one oil lamp, {HERO}, pale and feverish, rising from a cot and gripping "
                  f"his sword, a young soldier stepping back in awe, {LOOK}",
 "3-charge": f"night battle outside a fort, {HERO} on a white horse charging straight at the camera through smoke and torchlight, "
             f"sword raised, Sikh cavalry behind him, {LOOK}",
 "4-last-order": f"close-up of {HERO} lying still on a cot by torchlight, gripping the hand of a young Sikh officer and speaking "
                 f"firmly, eyes burning with resolve, {LOOK}",
}
tok = os.environ["HF_TOKEN"]
try: c = Client("black-forest-labs/FLUX.1-dev", token=tok)
except TypeError: c = Client("black-forest-labs/FLUX.1-dev", hf_token=tok)
os.makedirs("history/samples/nalwa-redo", exist_ok=True)
for i, (name, p) in enumerate(SHOTS.items()):
    try:
        r = c.predict(p, 7 + i, False, 768, 1344, 3.5, 28, api_name="/infer")
        src = r[0] if isinstance(r, (list, tuple)) else r
        shutil.copy(src, f"history/samples/nalwa-redo/{name}.webp"); print("ok", name)
    except Exception as e:
        print("failed", name, repr(e)[:300])
