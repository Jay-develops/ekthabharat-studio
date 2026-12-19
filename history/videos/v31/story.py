"""Video 31 - Hari Singh Nalwa, the redo (Jay rejected v30 on Dec 17: "no goosebumps moment, trash animation, no story line";
Dec 19: "make it intriguing and hooking, not plain video").

Built like the two hits, Santaji (3.8K views, 87% watched) and Jaimal Patta (3.4K, 88%): a mystery in the first 2 seconds,
one short line per shot (about 25 fast cuts in ~65 s), gold key words, booms on the big moments, and the opening question
answered by the twist at the end. Sharp FLUX.1-dev stills with camera moves; 3 shots move (Wan 2.2).
Facts: Britannica (Hari Singh Nalwa); Wikipedia (Hari Singh Nalwa; Battle of Jamrud, 30 April 1837: Nalwa, ill at Peshawar,
rode to relieve Jamrud, was mortally wounded and asked that his death be kept secret until help came from Lahore).
The tiger, the mothers' saying and the Afghans believing him alive are traditional accounts, told with "कहते हैं" / "कहा जाता है"."""

LINES = [
    ("hook", "1837… उनका सेनापति मर चुका था।", "low, slow, a chilling secret, close to the mic", 0.15),
    ("hook", "फिर भी हज़ारों अफ़ग़ान… उस क़िले में घुसने से डरे। क्यों?", "tense, rising, end on a sharp question", 0.3),
    ("tiger", "कहते हैं, जवानी में एक बाघ उन पर झपटा।", "fast, breathless, danger", 0.05),
    ("tiger", "तलवार हाथ से छूट गई…", "a gasp, sudden", 0.05),
    ("tiger", "फिर भी उन्होंने बाघ को… अकेले मार गिराया!", "thrilling, punch the last word", 0.15),
    ("tiger", "तभी से नाम पड़ा… हरि सिंह नलवा।", "proud, slow, every word weighed", 0.3),
    ("fear", "अफ़ग़ान माएँ रोते बच्चों से कहती थीं…", "low, eerie", 0.05),
    ("fear", "चुप हो जा… वरना हरि सिंह आ जाएगा!", "a frightened mother's hushed whisper", 0.3),
    ("khyber", "सदियों से हमलावर ख़ैबर से भारत में घुसते थे।", "grave, heavy", 0.05),
    ("khyber", "नलवा ने वहीं… जमरूद का क़िला खड़ा कर दिया।", "a proud turn, strong", 0.3),
    ("trap", "अप्रैल 1837… क़िले में बस कुछ सौ सिपाही।", "tense, quiet, a clock ticking", 0.05),
    ("trap", "और सामने… हज़ारों अफ़ग़ान।", "ominous, slow", 0.05),
    ("trap", "और नलवा… बीमार पड़े थे।", "worried, low", 0.2),
    ("rise", "पर ख़बर सुनते ही… वो उठे…", "building, determined", 0.0),
    ("rise", "और सीधे दुश्मन पर टूट पड़े!", "explosive, a war cry", 0.1),
    ("rise", "अफ़ग़ान फ़ौज पीछे हटने लगी…", "fast, triumphant", 0.05),
    ("rise", "तभी… उन्हें गोलियाँ लगीं।", "sudden, a gut punch, then silence", 0.4),
    ("order", "आख़िरी साँसों में हुक्म दिया…", "slow, heavy, hushed", 0.1),
    ("order", "मेरी मौत की ख़बर… किसी को मत देना।", "a weak but iron-willed whisper", 0.5),
    ("twist", "रात भर… क़िले पर उनका झंडा लहराता रहा।", "goosebumps, slow, rising", 0.05),
    ("twist", "सुबह अफ़ग़ानों ने ऊपर देखा…", "hushed, building", 0.05),
    ("twist", "कहा जाता है, उन्हें लगा… नलवा ज़िंदा है।", "the reveal, chills", 0.1),
    ("twist", "और वो आगे नहीं बढ़े… जब तक मदद नहीं आ गई।", "proud, strong", 0.2),
    ("twist", "जो मर कर भी… क़िला बचा गया।", "slow, goosebumps, every word heavy", 0.6),
    ("end", "ये कहानी उस दोस्त को भेजिए… जिसे लगता है हमारे हीरो कम थे।", "warm, a friendly challenge", 0.8),
]

GOLD = ["मर", "क्यों?", "बाघ", "अकेले", "नलवा।", "नलवा", "माएँ", "ख़ैबर", "जमरूद", "सौ", "हज़ारों", "बीमार", "टूट", "गोलियाँ",
        "मौत", "झंडा", "ज़िंदा", "क़िला", "हीरो"]
SCENE_LEAD = {"hook": 0.0}
SCENE_EXTRA = {}
MUSIC = {"drums": {"tiger": (126, 0.3), "rise": (132, 0.34), "khyber": (100, 0.22)}, "pulse": ["hook", "trap", "order"],
         "hits": [("hook", 0), ("hook", 1), ("tiger", 2), ("tiger", 3), ("rise", 1), ("rise", 3), ("twist", 2), ("twist", 4)],
         "rise": [("tiger", 3), ("rise", 1), ("twist", 2)], "quiet": ["order"]}
GROUPS = [["hook", "tiger", "fear"], ["khyber", "trap", "rise", "order"], ["twist", "end"]]
GROUP_MOOD = ["a chilling mystery cold open, then a breathless fight with a tiger and an eerie whisper of fear",
              "the weight of invasions, a ticking trap, a war-cry charge, a sudden gunshot silence and a dying iron order",
              "slow-building goosebumps to a proud reveal, then a warm, friendly challenge"]
TITLE = "Hari Singh Nalwa - The Dead General Who Saved Jamrud"
FILE_NAME = "31 - Hari Singh Nalwa - Jamrud 1837.mp4"

# ---------------------------------------------------------------- pictures and clips (history/wan.py + history/build_wan.py)
IMG = "dev"
HOOK = ["1837, जमरूद", "मुर्दे से डर गई फ़ौज?"]
COVER_SHOT = 19
HERO = ("Hari Singh Nalwa, a tall powerful Sikh general in his forties with a long thick black beard, a dark blue dastar "
        "turban with a steel chakram ring on it, steel chainmail over a saffron tunic, saffron waist sash, no forehead mark")
STYLE = ("cinematic film still from an epic historical movie, photorealistic, 1830s Punjab and the Afghan frontier, "
         "dramatic lighting, rich colour grade, shallow depth of field, highly detailed faces, vertical 9:16 composition")
# (line indexes, picture, motion) - motion "" = a still with a camera move; 3 shots move with Wan 2.2
SHOTS = [
    ([0], "dawn mist over a stone fort at the mouth of the Khyber pass, a lone saffron Sikh flag on its tower, a vast Afghan "
          "army halted below in the fog, cold blue light, ominous", ""),
    ([1], "close-up of a frightened Afghan warrior's face with a dark turban and beard, staring up at a fort in the morning fog, "
          "hundreds of warriors behind him hesitating", ""),
    ([2], "action shot at dusk in tall jungle grass: a huge Bengal tiger in mid-air leaping onto a young bearded Sikh warrior "
          "in a dark blue turban and saffron tunic, the warrior thrown backwards with his arms up in shock, claws inches from him, "
          "motion blur, dust and grass flying", ""),
    ([3], "close-up of a curved sword spinning through the air above tall grass at dusk, a tiger's paw in the foreground", ""),
    ([4], "a young bearded Sikh warrior in a dark blue turban and saffron tunic on the ground locked in a fierce struggle with "
          "a huge Bengal tiger, his bare hands forcing its open jaws apart, muscles straining, face roaring with effort, dust "
          "and grass flying in golden evening light", ""),
    ([5], f"heroic low-angle portrait of {HERO} standing tall at sunrise, a saffron flag behind him, looking into the distance", ""),
    ([6], "night, inside a mud-brick house in an Afghan mountain village, a mother in a dark shawl holding her crying small "
          "child beside an oil lamp, glancing fearfully at the wooden door", ""),
    ([7], "extreme close-up of an Afghan mother's face lit by an oil lamp, finger on her lips, whispering, her small child's "
          "wide frightened eyes beside her", ""),
    ([8], "the Khyber Pass, a long column of armed invaders with horses and camels winding through steep barren brown mountains, "
          "dust in harsh sunlight, high wide view", ""),
    ([9], f"{HERO} standing on a hill with arms crossed, watching a massive stone fort rise at the mouth of a mountain pass, "
          "a saffron flag on the fort, workers carrying stones", ""),
    ([10], "a small group of Sikh soldiers with muskets on a stone fort wall at dusk, tense faces, looking out over the parapet", ""),
    ([11], "a vast Afghan army with banners and cavalry spread across a valley below a fort at dusk, campfires, thousands of men", ""),
    ([12], f"inside a dim room in Peshawar lit by an oil lamp, {HERO} lying on a cot, feverish and pale, a messenger rushing in "
           "through the door", ""),
    ([13], f"inside a dim room lit by an oil lamp, {HERO}, pale and feverish, rising from a cot and gripping his sword, a young "
           "soldier stepping back in awe",
           "the general pushes himself up from the cot and lifts his sword, the lamp flame flickers, slow push in"),
    ([14], f"night battle outside a fort, {HERO} on a white horse charging straight at the camera through smoke and torchlight, "
           "sword raised, Sikh cavalry behind him",
           "the horse gallops toward the camera, the general swings his sword, cavalry charges behind, sparks and smoke, fast action"),
    ([15], "Afghan warriors turning and falling back in panic through smoke and dust below a fort, torchlight, chaos", ""),
    ([16], f"{HERO} on a white horse in the smoke of battle, suddenly reeling back in the saddle, eyes wide, sword lowering, "
           "torchlight", ""),
    ([17], f"inside a dim stone fort room lit by one torch, {HERO} lying on a cot, gripping the hand of a young Sikh officer "
           "kneeling beside him, speaking firmly", ""),
    ([18], f"extreme close-up of {HERO}'s face by torchlight, eyes burning with resolve, whispering", ""),
    ([19], "night, a stone fort tower against a starry sky, a saffron Sikh flag flying high in the wind, torches on the walls", ""),
    ([20], "dawn, Afghan warriors at the foot of a stone fort looking up in fear, mist, the first sunlight on the walls", ""),
    ([21], "dawn, a stone fort at the mouth of a mountain pass, a saffron Sikh flag still flying on its tower in golden sunrise "
           "light, the Afghan army below lowering weapons",
           "the flag flutters strongly in the wind, golden sunrise light grows, the soldiers below slowly step back, camera rises"),
    ([22], "Sikh cavalry reinforcements riding hard over a ridge toward a fort at sunrise, saffron flags, dust", ""),
    ([23], f"silhouette of {HERO} standing on the fort rampart against a blazing golden sunrise, wind in his sash, a saffron flag beside him", ""),
    ([24], f"{HERO} looking straight at the viewer, proud and calm, golden light, a fort and mountains behind", ""),
]
