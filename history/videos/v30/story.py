"""Video 30 - Hari Singh Nalwa, made with AI video clips (Wan 2.2) instead of drawn scenes.
Same script and voice as v29 (cartoon version, never posted).

Video 29 - Hari Singh Nalwa, the Sikh general Afghan mothers used to hush their children with (1791-1837). Storytelling script (Hindi), about 1 minute.

Format v4 (Dec 2026), built from Santaji (1:06, 3.5K views) and Jaimal Patta (1:09, 2.6K views): about one minute,
one danger/curiosity line over a banner on the first frame, the hero shown doing extraordinary things, a twist, a reason to share.
The tiger, the mothers' saying and the hidden death come from traditional accounts; framed with "कहते हैं" / "कहा जाता है".
Sources: Britannica (Hari Singh Nalwa), Wikipedia (Hari Singh Nalwa; Battle of Jamrud; Fort Jamrud; Sikh Empire)."""

LINES = [
    ("hook_mother", "अफ़ग़ानिस्तान की माएँ रोते बच्चों को… एक भारतीय के नाम से डराती थीं।", "low, tense, close to the mic, a secret", 0.2),
    ("hook_mother", "चुप हो जा… वरना हरि सिंह आ जाएगा!", "a hushed, frightened mother's whisper", 0.35),
    ("tiger", "कहते हैं, शिकार पर एक बाघ उन पर झपट पड़ा… तलवार तक हाथ से छूट गई।", "fast, breathless, building danger", 0.15),
    ("tiger", "फिर भी हरि सिंह ने उस बाघ को… अकेले मार गिराया!", "a thrilling reveal, punch the last word", 0.3),
    ("tiger", "तभी से नाम पड़ा — नलवा।", "proud, slow", 0.3),
    ("march", "रणजीत सिंह के इस सेनापति ने मुल्तान, कश्मीर… और पेशावर तक जीत लिया।", "rising, energetic, like a drumroll", 0.3),
    ("khyber", "सदियों से हमलावर ख़ैबर दर्रे से भारत में घुसते थे।", "grave, heavy", 0.15),
    ("khyber", "पर नलवा ने ख़ैबर के मुहाने पर ही… जमरूद का क़िला खड़ा कर दिया।", "a proud turn, strong", 0.35),
    ("jamrud", "1837… हज़ारों अफ़ग़ान जमरूद पर टूट पड़े। नलवा बुरी तरह घायल हुए।", "urgent, then hurt", 0.3),
    ("jamrud", "आख़िरी साँसों में बोले — मेरी मौत की ख़बर… किसी को मत बताना।", "a weak, determined whisper", 0.35),
    ("twist", "कहा जाता है, दुश्मन को लगा नलवा ज़िंदा है… और जमरूद का क़िला नहीं गिरा।", "goosebumps, slow, proud", 0.3),
    ("end", "ये कहानी उस दोस्त को भेजिए, जो सोचता है भारत ने सिर्फ़ हमले झेले।", "warm, a friendly challenge", 0.8),
]

SCENE_LEAD = {"hook_mother": 0.0}
SCENE_EXTRA = {}
MUSIC = {"drums": {"tiger": (124, 0.3), "march": (112, 0.28), "jamrud": (120, 0.3)}, "pulse": ["hook_mother", "khyber"],
         "hits": [("hook_mother", 1), ("tiger", 1), ("khyber", 1), ("twist", 0)],
         "rise": [("march", 0), ("twist", 0)], "quiet": ["hook_mother"]}
GROUPS = [["hook_mother", "tiger", "march"], ["khyber", "jamrud"], ["twist", "end"]]
GROUP_MOOD = ["a whispered, frightening cold open, then a breathless fight with a tiger and a drumroll of victories",
              "the weight of centuries of invasions, a proud turn, then a last stand and a dying whisper",
              "goosebumps and pride, then a warm, friendly challenge"]
TITLE = "Hari Singh Nalwa - The Name Afghan Mothers Feared"
FILE_NAME = "30 - Hari Singh Nalwa - Jamrud 1837.mp4"

# ---------------------------------------------------------------- AI video (history/wan.py + history/build_wan.py)
HOOK = ["अफ़ग़ान माएँ", "किस भारतीय से डरती थीं?"]
COVER_SHOT = 3
HERO = ("Hari Singh Nalwa, a tall powerful Sikh general in his forties with a long thick black beard, a dark blue dastar "
        "turban with a steel chakram ring on it, steel chainmail armour over a saffron tunic, a saffron waist sash")
STYLE = ("cinematic photorealistic 3D film still from an epic historical movie, 1830s Punjab and the Afghan frontier, "
         "dramatic lighting, rich colour, highly detailed, sharp focus, vertical 9:16 composition")
# (line indexes, picture for the first frame, what moves in the clip)
SHOTS = [
    ([0], "night, inside a mud-brick house in an Afghan mountain village, a frightened Afghan mother in a dark shawl holds "
          "her crying small child close beside an oil lamp, glancing fearfully at the wooden door",
          "the child cries, the mother pulls the child close and looks at the door in fear, the lamp flame flickers, slow push in"),
    ([1], "extreme close-up of an Afghan mother's face lit by an oil lamp, her finger on her lips, whispering, "
          "her small child's wide frightened eyes beside her face",
          "the mother whispers with a finger on her lips, the child falls silent and stares with wide eyes, camera moves slowly closer"),
    ([2], f"{HERO}, in a dense jungle at dusk, a huge Bengal tiger leaps at him out of the tall grass, his sword knocked "
          "out of his hand and flying through the air",
          "the tiger pounces with claws out, the warrior staggers back as his sword falls, fast dramatic action, leaves and dust flying"),
    ([3, 4], f"{HERO}, wrestling a huge Bengal tiger with his bare hands in tall grass, gripping its jaws, muscles straining, "
             "dust in golden evening light",
             "the warrior forces the tiger down to the ground with his bare hands, then rises and stands tall, breathing hard, victorious, camera slowly circles"),
    ([5], f"a huge Sikh cavalry army charging across a vast plain at sunrise, saffron triangular flags, dust clouds, led at the "
          f"front by {HERO} on a white horse, sword raised",
          "the cavalry charges toward the camera, horses gallop, flags wave, dust rises, epic tracking shot"),
    ([6], "the Khyber Pass, a long column of armed invaders with horses and camels winding through steep barren brown "
          "mountains, dust in harsh sunlight, wide high view",
          "the column of invaders marches slowly through the pass, dust drifts, slow aerial drift forward"),
    ([7], f"{HERO}, standing on a hill with arms crossed, watching hundreds of workers build a massive stone fort at the "
          "mouth of a mountain pass, a saffron flag on the fort, mountains behind",
          "workers lift stones and the fort walls rise, the saffron flag waves, the general watches proudly, camera slowly rises"),
    ([8], f"night battle, thousands of Afghan warriors storming the walls of a stone fort with ladders, fire and smoke, "
          f"{HERO} fighting fiercely on the rampart, torchlight on his armour",
          "chaotic battle, warriors climb ladders, the general swings his sword and drives them back, then steadies himself against the wall, sparks and smoke"),
    ([9], f"inside a dim stone fort chamber lit by one torch, {HERO} resting exhausted on a cot, armour loosened, gripping the hand of a "
          "young Sikh soldier kneeling beside him",
          "the tired general lifts his head slightly and speaks quietly to the soldier, the soldier nods with tears in his eyes, the torch flickers"),
    ([10], "dawn, a stone fort at the mouth of a mountain pass, a saffron Sikh flag still flying high on its tower, an Afghan "
           "army in the foreground hesitating, looking up at the fort in fear",
           "the flag flutters in the wind, the Afghan soldiers lower their weapons and slowly step back, sunrise light grows"),
    ([11], f"{HERO}, standing proudly on a fort rampart at golden sunset, wind in his saffron sash, looking straight at the "
           "viewer, mountains behind",
           "wind blows his sash and the flag, he turns his head and looks straight into the camera, proud and calm, slow push in"),
]
