"""Video 15 - Mangal Pandey at Barrackpore (29 March 1857) and the spark of 1857. Storytelling script (Hindi), under 2 minutes.

Sources: Britannica (Mangal Pandey; Indian Mutiny), Wikipedia (Mangal Pandey; 34th Bengal Native Infantry; Enfield cartridge controversy; Indian Rebellion of 1857)."""

LINES = [
("hook_parade", "29 मार्च 1857। बैरकपुर का परेड ग्राउंड। एक अकेला सिपाही… हाथ में भरी हुई बंदूक।", "tense, close to the mic", 0.15),
("hook_parade", "वो चिल्लाया — भाइयो, उठो! … और गोली चल गई।", "a desperate shout, then sudden", 0.2),
("hook_parade", "उस एक गोली की गूँज… पूरे अंग्रेज़ी राज ने सुनी।", "low, ominous, leave it hanging", 0.25),
("title", "मंगल पांडे… 1857 की पहली चिंगारी।", "proud, strong", 0.3),
("sepoy", "बलिया का एक नौजवान, कंपनी की चौंतीसवीं बंगाल नेटिव इन्फ़ैंट्री का सिपाही। एक आम सिपाही… जिसे पूरा देश याद रखने वाला था।", "warm, then a hint of destiny", 0.2),
("cartridge", "फिर आई नई एनफ़ील्ड राइफ़ल। उसका कारतूस दाँत से काटकर खोलना पड़ता था।", "serious, building", 0.15),
("cartridge", "और छावनियों में ख़बर फैली — इन कारतूसों पर गाय और सूअर की चर्बी लगी है!", "shocked, urgent", 0.15),
("cartridge", "हिंदू हो या मुसलमान… हर सिपाही का धर्म दाँव पर था। ग़ुस्सा उबल रहा था।", "grave, heavy", 0.25),
("clash", "उस दोपहर मंगल पांडे ने अंग्रेज़ अफ़सरों को ललकारा… और उन पर टूट पड़े।", "fast, intense", 0.15),
("clash", "जमादार ईश्वरी प्रसाद को हुक्म मिला — पकड़ो उसे! उन्होंने साफ़ मना कर दिया।", "tense, then defiant", 0.15),
("clash", "आख़िरकार अंग्रेज़ों ने उन्हें घेर लिया। मंगल पांडे घायल होकर पकड़े गए।", "heavy, slowing down", 0.25),
("hang", "8 अप्रैल 1857। तय तारीख़ से पहले ही… उन्हें फाँसी दे दी गई।", "sad, grave", 0.2),
("hang", "अंग्रेज़ों को लगा, बात यहीं ख़त्म हो गई। वो ग़लत थे।", "quiet, then a knowing warning", 0.25),
("spark", "एक महीने बाद, 10 मई को मेरठ में सिपाही उठ खड़े हुए… और सीधे दिल्ली की ओर कूच किया।", "rising, urgent", 0.15),
("spark", "आग पूरे उत्तर भारत में फैल गई… 1857 की क्रांति!", "triumphant, full power", 0.25),
("twist", "और अंग्रेज़ इतने डरे… कि हर बाग़ी सिपाही को एक ही नाम से बुलाने लगे — पांडे।", "amused, a reveal", 0.3),
("end", "अब आप बताइए — 1857 का सबसे बड़ा नायक कौन? मंगल पांडे, रानी लक्ष्मीबाई, या तात्या टोपे? कमेंट में लिखिए।", "warm, proud, friendly", 0.6),
]

SCENE_LEAD = {"hook_parade": 0.0}
SCENE_EXTRA = {"title": 0.3}
MUSIC = {"drums": {"clash": (112, 0.28), "spark": (120, 0.32)}, "pulse": ["hook_parade", "cartridge"],
         "hits": [("hook_parade", 1), ("title", 0), ("hang", 0), ("spark", 1)], "rise": [("spark", 0), ("twist", 0)], "quiet": ["hang"]}
GROUPS = [["hook_parade", "title", "sepoy", "cartridge"], ["clash", "hang"], ["spark", "twist", "end"]]
GROUP_MOOD = ["a tense cold open, then rising anger and fear",
              "a desperate act, defiance, then a sad execution",
              "a fire spreading, triumph, then a wry reveal"]
TITLE = "Mangal Pandey - The Spark of 1857"
FILE_NAME = "15 - Mangal Pandey - 1857.mp4"
