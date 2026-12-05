"""Video 20 - Chandrashekhar Azad: the last bullet. Storytelling script (Hindi), under 2 minutes.

Format v3 (Dec 2026), built from the v17/v18 numbers (viewers leave in the first 15 s, nobody shares):
- line 1 is a question the viewer needs answered, said over a banner on the very first frame; no title card
- the viewer is put inside the story ("सोचिए, आप...") before any history is told
- every beat ends on a small cliffhanger, the hero speaks in his own words
- the last scene answers the first line, and the share line names who to send it to
The 15 lashes and the officers' fear afterwards come from the traditional accounts; framed with "कहते हैं".
Sources: Wikipedia (Chandra Shekhar Azad; Kakori conspiracy; Alfred Park), Britannica, Allahabad Museum."""

LINES = [
    ("hook_park", "चारों तरफ़ अंग्रेज़ पुलिस। पिस्तौल में बची है सिर्फ़ एक गोली… और ये आदमी उसे दुश्मन पर नहीं चलाता।", "urgent, close to the mic, no build-up", 0.15),
    ("hook_park", "क्यों? इसका जवाब छुपा है… एक पंद्रह साल के लड़के की कसम में।", "low, intriguing, leave it hanging", 0.3),
    ("court", "सोचिए, आप पंद्रह साल के हैं… और अंग्रेज़ जज के सामने खड़े हैं।", "intimate, drawing the listener in", 0.2),
    ("court", "जज ने पूछा — नाम? लड़का बोला — आज़ाद! पिता का नाम? स्वतंत्रता! घर? जेल!", "each answer prouder and cheekier", 0.3),
    ("lashes", "जज भड़क गया। सज़ा मिली पंद्रह कोड़े। कहते हैं, हर कोड़े पर वो बस एक ही बात चिल्लाता रहा…", "tense, building", 0.1),
    ("lashes", "भारत माता की जय!", "a defiant shout", 0.3),
    ("lashes", "और उसी दिन उसने कसम खाई — अंग्रेज़ मुझे कभी ज़िंदा नहीं पकड़ पाएँगे।", "quiet, iron-hard, slow", 0.4),
    ("leader", "वो लड़का बड़ा होकर बना चंद्रशेखर आज़ाद। काकोरी में ट्रेन रोककर अंग्रेज़ों का ख़ज़ाना लूटा… और भगत सिंह जैसे वीरों का सेनापति बना।", "energetic, admiring", 0.2),
    ("leader", "पुलिस सालों ढूँढती रही। पर आज़ाद कभी साधु बनकर, कभी किसी और भेस में… उनकी आँखों के सामने से निकल जाते।", "playful, a little smug", 0.3),
    ("stand", "फिर 27 फ़रवरी 1931… किसी अपने ने मुख़बिरी कर दी। इलाहाबाद के अल्फ़्रेड पार्क में आज़ाद घिर गए।", "grave, the trap closes", 0.2),
    ("stand", "अकेले एक पिस्तौल से वो पूरी पुलिस से लड़ते रहे… और पहले अपने साथी को वहाँ से सुरक्षित निकाला।", "fierce, fast", 0.25),
    ("stand", "फिर पिस्तौल में बची… आख़िरी गोली। और आज़ाद को याद आई, दस साल पुरानी वो कसम।", "slowing right down, a held breath", 0.5),
    ("stand", "उन्होंने अपनी कसम निभाई। अंग्रेज़ उन्हें कभी ज़िंदा नहीं पकड़ पाए।", "very quiet, proud", 0.6),
    ("twist", "आज़ाद जिए भी आज़ाद… और गए भी आज़ाद। उम्र सिर्फ़ चौबीस साल।", "proud, moved", 0.3),
    ("twist", "आज उस पार्क का नाम है… चंद्रशेखर आज़ाद पार्क।", "a slow proud reveal", 0.4),
    ("end", "ये वीडियो उस दोस्त को भेजिए, जो कहता है कि आज के बच्चों को इतिहास से क्या लेना। और कमेंट में लिखिए — आज़ाद अमर रहें।", "warm, proud, friendly", 0.7),
]

SCENE_LEAD = {"hook_park": 0.0}
SCENE_EXTRA = {}
MUSIC = {"drums": {"leader": (112, 0.26), "stand": (120, 0.3)}, "pulse": ["hook_park", "court"],
         "hits": [("hook_park", 0), ("lashes", 1), ("stand", 0), ("stand", 3)],
         "rise": [("lashes", 2), ("twist", 0)], "quiet": ["twist"]}
GROUPS = [["hook_park", "court", "lashes"], ["leader", "stand"], ["twist", "end"]]
GROUP_MOOD = ["a gripping cold open, then an intimate, defiant boy and a vow",
              "a daring rebel, then a tense last stand that slows to silence",
              "quiet pride, then warmth"]
TITLE = "Chandrashekhar Azad - The Last Bullet"
FILE_NAME = "20 - Chandrashekhar Azad - Aakhri Goli.mp4"
