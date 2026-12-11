"""Video 29 - Hari Singh Nalwa, the Sikh general Afghan mothers used to hush their children with (1791-1837). Storytelling script (Hindi), about 1 minute.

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
FILE_NAME = "29 - Hari Singh Nalwa - Jamrud 1837.mp4"
