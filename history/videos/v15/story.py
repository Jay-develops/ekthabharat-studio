"""Video 15 - Mangal Pandey and the spark of 1857. Loop format (about 50 s): opens on the question the ending answers,
and the last line runs straight into the first, so the Short replays seamlessly.

Sources: Britannica (Mangal Pandey; Indian Mutiny), Wikipedia (Mangal Pandey; 34th Bengal Native Infantry; Enfield cartridge controversy; Indian Rebellion of 1857)."""

LINES = [
("hook", "अंग्रेज़ हर बाग़ी हिंदुस्तानी सिपाही को एक ही नाम से बुलाने लगे… पांडे!", "urgent and intriguing, starting mid-thought with no breath before, close to the mic", 0.1),
("hook_parade", "वजह था एक सिपाही। 29 मार्च 1857, बैरकपुर। हाथ में भरी हुई बंदूक।", "tense, quick", 0.1),
("hook_parade", "वो चिल्लाया — भाइयो, उठो! … और गोली चल गई।", "a desperate shout, then sudden", 0.15),
("cartridge", "नाम था मंगल पांडे। ग़ुस्सा था नए कारतूस पर, जिसे दाँत से काटना पड़ता था।", "serious, quick", 0.1),
("cartridge", "अफ़वाह थी, उस पर गाय और सूअर की चर्बी लगी है!", "shocked", 0.1),
("cartridge", "हिंदू हो या मुसलमान, हर सिपाही का धर्म दाँव पर था।", "grave", 0.15),
("clash", "मंगल पांडे अकेले अंग्रेज़ अफ़सरों पर टूट पड़े।", "fast, intense", 0.1),
("clash", "हुक्म मिला, पकड़ो उसे! पर जमादार ईश्वरी प्रसाद ने साफ़ मना कर दिया।", "tense, then defiant", 0.1),
("clash", "आख़िर में घायल मंगल पांडे पकड़े गए।", "heavy", 0.15),
("hang", "8 अप्रैल को, तय तारीख़ से पहले ही, उन्हें फाँसी दे दी गई।", "sad, grave", 0.1),
("hang", "अंग्रेज़ों को लगा, क़िस्सा ख़त्म। वो ग़लत थे।", "quiet, then a knowing warning", 0.15),
("spark", "एक महीने बाद मेरठ में सिपाही उठ खड़े हुए, और सीधे दिल्ली की ओर कूच किया।", "rising, urgent", 0.1),
("spark", "आग पूरे उत्तर भारत में फैल गई। 1857 की क्रांति!", "triumphant, full power", 0.15),
("loop", "मंगल पांडे का नाम इतना गूँजा, कि उस दिन के बाद…", "low and knowing, the voice stays up and unfinished as if the sentence carries on", 0.0),
]

SCENE_LEAD = {"hook": 0.0}
SCENE_EXTRA = {"loop": 0.0}
MUSIC = {"drums": {"clash": (112, 0.28), "spark": (120, 0.32)}, "pulse": ["hook_parade", "cartridge"],
         "hits": [("hook", 0), ("hook_parade", 1), ("hang", 0), ("spark", 1)], "rise": [("spark", 0)], "quiet": ["hang"]}
GROUPS = [["hook", "hook_parade", "cartridge"], ["clash", "hang"], ["spark", "loop"]]
GROUP_MOOD = ["an urgent riddle, then a tense, fast cold open and rising anger",
              "a desperate act, defiance, then a sad execution",
              "a fire spreading and triumph, then a low line that runs on"]
TITLE = "Mangal Pandey - Why the British called every rebel Pandey"
FILE_NAME = "15 - Mangal Pandey - 1857.mp4"
