"""Video 18 - Banda Singh Bahadur: the ascetic who became a general and took Sirhind (Chappar Chiri, May 1710). Storytelling script (Hindi), under 2 minutes.

Hero-first format (Dec 2026). The doe story and his words to the Guru come from the traditional accounts; framed with "कहते हैं".
Guru Gobind Singh Ji is never drawn as a figure: the scene shows only light.
The Sahibzadas' ages differ slightly between accounts, so the script says "दस साल से भी कम".
Sources: Britannica (Banda Singh Bahadur), Wikipedia (Banda Singh Bahadur; Battle of Chappar Chiri; Siege of Gurdas Nangal), Ganda Singh (Life of Banda Singh Bahadur)."""

LINES = [
    ("hook_charge", "कुछ साल पहले तक ये आदमी एक साधु था। आँखें बंद… हाथ में माला।", "low, intriguing, close to the mic", 0.15),
    ("hook_charge", "और आज वो तलवार लिए सबसे आगे दौड़ रहा था… उस शहर की ओर, जिससे पूरा पंजाब काँपता था।", "urgent, rising", 0.2),
    ("hook_charge", "सरहिंद। आज उसका हिसाब होना था।", "cold, final, leave it hanging", 0.3),
    ("title", "बंदा सिंह बहादुर… साधु, जो सेनापति बन गया।", "proud, strong, each phrase lands", 0.3),
    ("ashram", "कहते हैं, शिकार में एक हिरणी उनके तीर से मरी… और वो सब छोड़कर बैरागी बन गए। नांदेड़ में, गोदावरी किनारे आश्रम बना लिया।", "calm, a story by the fire", 0.25),
    ("guru", "1708 में उस आश्रम में आए… गुरु गोबिंद सिंह जी।", "reverent, slow", 0.25),
    ("guru", "उन्होंने कहा — मैं आपका बंदा हूँ। और नाम पड़ा… बंदा सिंह बहादुर।", "moved, then proud", 0.25),
    ("guru", "गुरु जी ने पाँच तीर, एक नगाड़ा और एक निशान देकर उन्हें पंजाब भेजा।", "steady, purposeful", 0.3),
    ("wound", "पंजाब में एक ज़ख़्म अभी हरा था। सरहिंद के सूबेदार वज़ीर ख़ान ने गुरु जी के दो छोटे साहिबज़ादों को… दीवार में ज़िंदा चुनवा दिया था। दोनों की उम्र, दस साल से भी कम।", "heavy, pained, slow", 0.5),
    ("march", "वो गिनती के साथियों के साथ चले थे। पर रास्ते भर किसान जुड़ते गए… और एक फ़ौज खड़ी हो गई!", "building, energetic", 0.2),
    ("battle", "मई 1710, चप्पड़ चिड़ी। सामने वज़ीर ख़ान की तोपें और हाथी… इधर ज़्यादातर के हाथ में बस तलवारें और भाले।", "tense, the odds are bad", 0.2),
    ("battle", "एक वक़्त क़तारें डगमगाने लगीं। तब बंदा सिंह ख़ुद सबसे आगे कूद पड़े!", "worried, then explosive", 0.15),
    ("battle", "लड़ाई पलट गई। वज़ीर ख़ान मारा गया… और सरहिंद जीत लिया गया।", "triumphant, then grave satisfaction", 0.4),
    ("rule", "फिर उन्होंने वो किया, जो किसी ने सोचा नहीं था। ज़मींदारों की ज़मीन… उसे जोतने वाले किसानों को दे दी। और सिक्के चलाए — अपने नहीं, गुरु के नाम के।", "admiring, proud", 0.4),
    ("fall", "1716 में मुग़लों ने उन्हें पकड़ लिया। कहा — धर्म छोड़ दो, जान बच जाएगी। उन्होंने मना कर दिया।", "grave, steady, unshakeable", 0.35),
    ("fall", "वो शहीद हो गए… पर जो चिंगारी उन्होंने जलाई, उसी से आगे चलकर सिख राज खड़ा हुआ।", "sad, then rising pride", 0.4),
    ("end", "ये कहानी उस दोस्त को भेजिए, जिसे लगता है अकेला आदमी कुछ नहीं बदल सकता। कमेंट में लिखिए — जय बंदा सिंह बहादुर।", "warm, proud, friendly", 0.7),
]

SCENE_LEAD = {"hook_charge": 0.0}
SCENE_EXTRA = {"title": 0.3}
MUSIC = {"drums": {"march": (100, 0.24), "battle": (122, 0.34)}, "pulse": ["hook_charge", "wound"],
         "hits": [("hook_charge", 2), ("title", 0), ("battle", 1), ("battle", 2)], "rise": [("march", 0), ("fall", 1)], "quiet": ["wound", "guru"]}
GROUPS = [["hook_charge", "title", "ashram", "guru"], ["wound", "march", "battle"], ["rule", "fall", "end"]]
GROUP_MOOD = ["an intriguing cold open, then calm reverence and a life changing",
              "an old pain, a people rising, then a furious battle that turns",
              "pride in a just ruler, then steady courage and lasting pride"]
TITLE = "Banda Singh Bahadur - The Ascetic Who Took Sirhind"
FILE_NAME = "18 - Banda Singh Bahadur - Sirhind.mp4"
