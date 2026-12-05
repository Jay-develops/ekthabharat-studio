"""Video 22 - Shivaji Maharaj and Afzal Khan, Pratapgad, 10 November 1659. Storytelling script (Hindi), under 2 minutes.

Format v3 (Dec 2026): the hook asks what he was wearing under his clothes, and the armour + wagh nakh reveal answers it
mid-video; the viewer is put in his place ("सोचिए...") before the history starts; the share line names the reader.
The temple at Tuljapur and the elder brother's death are from the accounts (Sarkar); "कहा जाता है" is used for the latter.
The 2024 loan of a wagh nakh from the V&A to Satara: its link to Shivaji is the museum's attribution, so "माना जाता है".
Sources: Wikipedia (Battle of Pratapgarh; Afzal Khan; Jiva Mahala; Wagh nakh), Jadunath Sarkar (Shivaji and His Times)."""

LINES = [
    ("hook_hug", "वो गले मिलने आया था… और कपड़ों में छुपा था एक खंजर।", "urgent, close to the mic, no build-up", 0.15),
    ("hook_hug", "पर उसे नहीं पता था… कि शिवाजी महाराज ने अपने कपड़ों के नीचे क्या पहन रखा है।", "intriguing, a sly smile, leave it hanging", 0.3),
    ("khan", "1659। बीजापुर का सबसे ख़ूँख़ार सेनापति अफ़ज़ल ख़ान, विशाल फ़ौज लेकर स्वराज को कुचलने निकला।", "ominous, heavy", 0.2),
    ("khan", "सोचिए… आपके सामने वो आदमी है, जिसने आपकी कुलदेवी तुळजा भवानी का मंदिर तोड़ा। और कहा जाता है, आपके बड़े भाई की मौत के पीछे भी उसी का हाथ था।", "intimate, the anger rising", 0.35),
    ("invite", "अफ़ज़ल ने संदेश भेजा — अकेले मिलो, सुलह की बात करेंगे। सबने कहा, मत जाइए… ये जाल है।", "tense, worried voices", 0.2),
    ("invite", "महाराज बोले — मैं जाऊँगा।", "calm, unshakeable", 0.4),
    ("armor", "मिलने से पहले उन्होंने कुर्ते के नीचे लोहे का कवच पहना, पगड़ी के अंदर लोहे की टोपी… और उँगलियों में छुपा लिया बाघनख। बाघ के पंजे जैसा हथियार।", "a secret being revealed, quick and sly", 0.35),
    ("meet", "10 नवंबर 1659, प्रतापगढ़। सामने दानव जैसा अफ़ज़ल ख़ान… और छोटे क़द के शिवाजी।", "tense, low", 0.2),
    ("meet", "अफ़ज़ल ने बाँहें फैलाईं… गले लगाया… और अचानक गर्दन दबोचकर पीठ पर खंजर चला दिया!", "slow, then a sudden shock", 0.15),
    ("meet", "खंजर कवच से टकराया… और फिसल गया।", "a held breath, then relief", 0.3),
    ("meet", "उसी पल चला शिवाजी का बाघनख… और विशाल अफ़ज़ल ख़ान लड़खड़ाकर गिर पड़ा।", "explosive, triumphant", 0.4),
    ("jiva", "अफ़ज़ल का अंगरक्षक सैय्यद बंडा तलवार लेकर झपटा… पर बीच में कूद पड़ा जीवा महाला।", "fast, heroic", 0.2),
    ("jiva", "आज भी महाराष्ट्र में कहते हैं — होता जीवा, म्हणून वाचला शिवा।", "proud, a well-loved saying", 0.4),
    ("win", "एक इशारे पर जंगल से मावले टूट पड़े… और अफ़ज़ल ख़ान की विशाल फ़ौज बिखर गई।", "triumphant, rising", 0.3),
    ("win", "और वो बाघनख? माना जाता है, वो आज भी मौजूद है… 2024 में उसे लंदन से महाराष्ट्र लाया गया।", "a slow proud reveal", 0.4),
    ("end", "ये कहानी उस दोस्त को भेजिए, जो मानता है कि जंग सिर्फ़ ताक़त से जीती जाती है। और कमेंट में लिखिए — जय भवानी, जय शिवाजी।", "warm, proud, friendly", 0.7),
]

SCENE_LEAD = {"hook_hug": 0.0}
SCENE_EXTRA = {}
MUSIC = {"drums": {"khan": (96, 0.22), "win": (120, 0.32)}, "pulse": ["hook_hug", "invite", "armor"],
         "hits": [("hook_hug", 0), ("meet", 1), ("meet", 3), ("jiva", 0)], "rise": [("win", 0)], "quiet": ["meet"]}
GROUPS = [["hook_hug", "khan", "invite", "armor"], ["meet", "jiva"], ["win", "end"]]
GROUP_MOOD = ["a gripping cold open, then a menacing enemy, a brave choice and a sly secret",
              "slow tension that explodes into a fight, then pride",
              "triumph, then warmth"]
TITLE = "Shivaji Maharaj vs Afzal Khan - Pratapgad"
FILE_NAME = "22 - Shivaji Maharaj - Afzal Khan.mp4"
