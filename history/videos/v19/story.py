"""Video 19 - Rani Abbakka Chowta of Ullal and the night she took her city back (16th century). Storytelling script (Hindi), under 2 minutes.

Hero-first format (Dec 2026): opens on the queen striking back the night her palace fell, and builds to that raid.
Details of the night raid, the fire arrows and her last days come from tradition and later accounts; framed with "कहते हैं".
Sources: Wikipedia (Abbakka Chowta; Ullal), Press Information Bureau (ICGS Rani Abbakka, 2012), India Post (stamp, 2003)."""

LINES = [
    ("hook_sea", "आधी रात। पुर्तगाली जहाज़ों पर अचानक आग के तीर बरसने लगे… पाल धू-धू कर जलने लगे।", "urgent, shocking, close to the mic", 0.15),
    ("hook_sea", "और किनारे पर तलवार उठाए खड़ी थी… एक रानी।", "a proud reveal, slow", 0.2),
    ("hook_sea", "वही रानी, जिसका महल उसी दिन छिन चुका था।", "intriguing, leave it hanging", 0.35),
    ("title", "रानी अब्बक्का चौटा… उल्लाल की वो निडर रानी।", "proud, strong", 0.3),
    ("ullal", "मंगलौर के पास छोटा-सा राज्य उल्लाल… मसालों का बंदरगाह।", "warm, setting the scene", 0.2),
    ("ullal", "उस दौर में समंदर पर पुर्तगालियों का दबदबा था। हर जहाज़ उनसे परमिट ले… हर राजा उन्हें कर दे।", "cold, arrogant", 0.25),
    ("refuse", "अब्बक्का ने साफ़ मना कर दिया — उल्लाल किसी को कर नहीं देगा! उनकी सेना में हिंदू, जैन, मुसलमान… सब कंधे से कंधा मिलाकर लड़ते थे।", "defiant, proud", 0.35),
    ("attack", "1555 में पुर्तगाली बेड़ा सबक़ सिखाने आया… और ख़ुद हारकर लौट गया।", "triumphant, a little amused", 0.2),
    ("attack", "पर 1568 में वो बड़ी फ़ौज लेकर लौटे। उल्लाल गिर गया… और महल पर कब्ज़ा हो गया।", "grave, ominous", 0.3),
    ("night", "सबने सोचा, रानी अब भाग जाएगी। पर कहते हैं, उसी रात वो सिर्फ़ दो सौ सैनिकों के साथ लौट आईं…", "whispered suspense, rising", 0.2),
    ("night", "और सीधे दुश्मन पर धावा बोल दिया! पुर्तगाली सेनापति मारा गया… और जलते तीरों ने जहाज़ों में आग लगा दी। यही थी वो रात, जिससे ये कहानी शुरू हुई!", "explosive, triumphant", 0.4),
    ("betray", "आख़िर में, कहते हैं अपनों के धोखे से वो पकड़ी गईं। पर क़ैद में भी… उन्होंने झुकने से इनकार कर दिया।", "sad, then unbroken", 0.4),
    ("twist", "उल्लाल ने उन्हें कभी नहीं भुलाया। आज भी वहाँ वीर रानी अब्बक्का उत्सव मनाया जाता है।", "warm, proud", 0.2),
    ("twist", "और भारतीय तटरक्षक बल के एक जहाज़ का नाम है… रानी अब्बक्का।", "proud, a slow reveal", 0.45),
    ("end", "ये कहानी उस दोस्त को भेजिए, जिसने रानी अब्बक्का का नाम नहीं सुना। और कमेंट में लिखिए — जय रानी अब्बक्का।", "warm, proud, friendly", 0.7),
]

SCENE_LEAD = {"hook_sea": 0.0}
SCENE_EXTRA = {"title": 0.3}
MUSIC = {"drums": {"attack": (110, 0.26), "night": (122, 0.32)}, "pulse": ["hook_sea", "ullal"], "hits": [("hook_sea", 1), ("title", 0), ("night", 1), ("twist", 1)],
         "rise": [("night", 0), ("twist", 1)], "quiet": ["betray"]}
GROUPS = [["hook_sea", "title", "ullal", "refuse"], ["attack", "night"], ["betray", "twist", "end"]]
GROUP_MOOD = ["a fiery cold open, then proud defiance",
              "victory, loss, then a daring night raid",
              "betrayal that does not break her, then pride"]
TITLE = "Rani Abbakka - The Night She Took Ullal Back"
FILE_NAME = "19 - Rani Abbakka - Ullal.mp4"
