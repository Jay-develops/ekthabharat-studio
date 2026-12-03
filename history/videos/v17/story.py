"""Video 17 - Baji Prabhu Deshpande and the stand at Ghod Khind (Pavan Khind), 13 July 1660. Storytelling script (Hindi), under 2 minutes.

Hero-first format (Dec 2026): opens inside the hero's impossible moment, shows the odds, builds to the one act he
personally does, ends on what it changed and a reason to send the video to a friend.
The two swords, his words to Shivaji Maharaj and the cannon signal come from the traditional accounts; framed with "कहते हैं".
The size of the Bijapur force differs between accounts, so the script says "हज़ारों".
Sources: Wikipedia (Battle of Pavan Khind; Baji Prabhu Deshpande; Siege of Panhala 1660), Jadunath Sarkar (Shivaji and His Times)."""

LINES = [
    ("hook_khind", "एक तंग घाटी। तीन सौ मावले… और सामने से आती हज़ारों की फ़ौज।", "urgent, close to the mic, no slow build-up", 0.15),
    ("hook_khind", "सबसे आगे खड़ा था एक आदमी… दोनों हाथों में तलवार लिए।", "low, in awe", 0.2),
    ("hook_khind", "उसकी बस एक ज़िद थी — जब तक तोप की आवाज़ नहीं आती… यहाँ से कोई नहीं गुज़रेगा।", "fierce, slow on the last words, leave it hanging", 0.3),
    ("title", "बाजी प्रभु देशपांडे… और पावनखिंड की लड़ाई।", "proud, strong, each phrase lands", 0.3),
    ("panhala", "साल 1660। शिवाजी महाराज पन्हाला के क़िले में घिरे थे। बाहर बीजापुर की विशाल सेना… और महीनों से घेरा।", "grave, setting the scene", 0.2),
    ("panhala", "फिर एक तूफ़ानी रात, मूसलाधार बारिश में, महाराज छह सौ साथियों के साथ चुपचाप निकल पड़े।", "hushed, tense, quick", 0.2),
    ("panhala", "मंज़िल थी विशालगढ़। पर दुश्मन को ख़बर लग गई… और हज़ारों सैनिक पीछे दौड़ पड़े।", "urgent, rising", 0.25),
    ("vow", "रास्ते में पड़ी घोड़खिंड — इतनी तंग घाटी, कि एक साथ बस कुछ ही आदमी निकल सकें।", "a discovery, quick", 0.2),
    ("vow", "यहीं बाजी प्रभु रुक गए। बोले — महाराज, आप विशालगढ़ पहुँचिए। ये घाटी मेरी ज़िम्मेदारी।", "calm, unshakeable", 0.25),
    ("vow", "कहते हैं, उन्होंने बस इतना कहा — पहुँचते ही तोप दाग़ दीजिएगा। तब तक मैं इन्हें रोके रखूँगा।", "steady, a promise", 0.35),
    ("stand", "तीन सौ बनाम हज़ारों। लहर पर लहर आती रही… और बाजी हर लहर को काटते रहे!", "energetic, relentless, rising", 0.15),
    ("stand", "शरीर पर घाव पर घाव। साथी गिरते गए… पर वो एक क़दम पीछे नहीं हटे।", "strained, defiant", 0.2),
    ("stand", "घंटों बीत गए। और कान… बस एक आवाज़ पर लगे थे।", "exhausted, slow, a held breath", 0.45),
    ("cannon", "और तब… दूर विशालगढ़ से तोप गरजी!", "a pause, then a burst of relief", 0.35),
    ("cannon", "महाराज सुरक्षित थे। कहते हैं, बाजी मुस्कुराए… और उसी घाटी में, हमेशा के लिए सो गए।", "soft, proud, heartbroken", 0.6),
    ("legacy", "शिवाजी महाराज ने उस घाटी को नया नाम दिया — पावनखिंड। यानी… पवित्र घाटी।", "reverent, slow", 0.3),
    ("legacy", "अगर उस दिन वो घाटी टूट जाती… तो शायद स्वराज की कहानी वहीं ख़त्म हो जाती।", "thoughtful, weighty", 0.4),
    ("end", "ये कहानी उस दोस्त को भेजिए, जिसने बाजी प्रभु का नाम नहीं सुना। और कमेंट में लिखिए — जय बाजी प्रभु।", "warm, proud, friendly", 0.7),
]

SCENE_LEAD = {"hook_khind": 0.0}
SCENE_EXTRA = {"title": 0.3}
MUSIC = {"drums": {"stand": (120, 0.34), "panhala": (96, 0.2)}, "pulse": ["hook_khind", "vow"],
         "hits": [("hook_khind", 1), ("title", 0), ("stand", 0), ("cannon", 0)], "rise": [("stand", 2)], "quiet": ["legacy"]}
GROUPS = [["hook_khind", "title", "panhala"], ["vow", "stand"], ["cannon", "legacy", "end"]]
GROUP_MOOD = ["a gripping cold open inside a last stand, then a tense night escape",
              "a calm vow, then a furious, exhausting fight",
              "relief and heartbreak, then quiet reverence and warmth"]
TITLE = "Baji Prabhu Deshpande - Pavan Khind"
FILE_NAME = "17 - Baji Prabhu Deshpande - Pavan Khind.mp4"
