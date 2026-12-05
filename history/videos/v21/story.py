"""Video 21 - Udham Singh: 21 years, one name. Storytelling script (Hindi), under 2 minutes.

Format v3 (Dec 2026): the hook corrects a belief most viewers hold (that he killed General Dyer), so the
question "then who, and why wait 21 years?" carries the whole video; the share line points at that same belief.
Udham at the Bagh that day and the soil vow are from tradition; framed with "कहते हैं".
Sources: Wikipedia (Udham Singh; Jallianwala Bagh massacre; Michael O'Dwyer; Reginald Dyer), Britannica."""

LINES = [
    ("hook_hall", "ज़्यादातर लोग सोचते हैं, ऊधम सिंह ने जनरल डायर को मारा था। पर डायर तो 1927 में… बीमारी से अपने बिस्तर पर मर चुका था।", "a confident myth-buster, close to the mic", 0.15),
    ("hook_hall", "तो फिर 1940 में, लंदन जाकर ऊधम सिंह ने गोली किसे मारी… और इक्कीस साल इंतज़ार क्यों किया?", "intriguing, leave it hanging", 0.3),
    ("bagh", "13 अप्रैल 1919, बैसाखी। अमृतसर के जलियाँवाला बाग़ में हज़ारों लोग… परिवार, बूढ़े, बच्चे।", "warm, then uneasy", 0.2),
    ("bagh", "जनरल डायर आया। इकलौता रास्ता बंद करवाया… और बिना चेतावनी गोलियाँ चलवा दीं। दस मिनट। सैकड़ों लाशें।", "grave, heavy, slow on the last words", 0.4),
    ("vow", "कहते हैं, उस दिन बाग़ में लोगों को पानी पिला रहा था एक उन्नीस साल का अनाथ लड़का… ऊधम सिंह।", "intimate, sad", 0.2),
    ("vow", "और इस क़त्लेआम को सही ठहराया था पंजाब के गवर्नर ने… माइकल ओ'डायर।", "cold, naming the enemy", 0.2),
    ("vow", "कहते हैं, ऊधम ने बाग़ की ख़ून से सनी मिट्टी मुट्ठी में उठाई… और वो नाम दिल पर लिख लिया।", "quiet, iron-hard", 0.4),
    ("years", "फिर शुरू हुआ इंतज़ार। अफ़्रीका, अमेरिका, फिर लंदन… पर वो एक नाम, इक्कीस साल तक नहीं भूले।", "restless, building", 0.3),
    ("shot", "13 मार्च 1940, लंदन। मंच पर बैठा था… वही ओ'डायर।", "tense, low", 0.2),
    ("shot", "भीड़ में बैठे ऊधम ने एक मोटी किताब खोली। अंदर पन्ने काटकर… रिवॉल्वर छुपा रखी थी।", "whispered suspense", 0.15),
    ("shot", "वो उठे… और इक्कीस साल पुराना हिसाब, वहीं चुका दिया।", "explosive, then still", 0.4),
    ("shot", "और वो भागे नहीं। वहीं खड़े रहे।", "proud, calm", 0.5),
    ("trial", "अदालत में नाम पूछा गया। जवाब मिला — राम मोहम्मद सिंह आज़ाद।", "proud, measured", 0.2),
    ("trial", "हिंदू, मुसलमान, सिख… और आज़ाद। एक नाम में पूरा हिंदुस्तान।", "moved, slow", 0.4),
    ("twist", "1940 में उन्हें फाँसी हुई। पर 1974 में उनकी अस्थियाँ भारत लौटीं… और पूरे देश ने सलाम किया।", "grave, then rising pride", 0.4),
    ("end", "ये कहानी उस दोस्त को भेजिए, जो अब भी सोचता है कि ऊधम सिंह ने डायर को मारा था। और कमेंट में लिखिए — शहीद ऊधम सिंह अमर रहें।", "warm, proud, friendly", 0.7),
]

SCENE_LEAD = {"hook_hall": 0.0}
SCENE_EXTRA = {}
MUSIC = {"drums": {"years": (100, 0.22), "shot": (116, 0.28)}, "pulse": ["hook_hall", "vow"],
         "hits": [("hook_hall", 0), ("bagh", 1), ("shot", 2)], "rise": [("years", 0), ("twist", 0)], "quiet": ["bagh", "trial"]}
GROUPS = [["hook_hall", "bagh", "vow"], ["years", "shot"], ["trial", "twist", "end"]]
GROUP_MOOD = ["a confident myth-busting open, then grief and a silent vow",
              "a long restless wait, then a tense, explosive reckoning",
              "proud calm, then lasting pride and warmth"]
TITLE = "Udham Singh - 21 Years, One Name"
FILE_NAME = "21 - Udham Singh - 21 Saal Ka Intezaar.mp4"
