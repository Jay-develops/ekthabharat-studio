"""Video 16 - Krishnadevaraya, Hampi and the Battle of Raichur (1520). Storytelling script (Hindi), under 2 minutes.

Hampi "as large as Rome" is from Domingo Paes; the rally at Raichur from Fernão Nunes. Tenali Rama stories are folk tradition.
Sources: Britannica (Krishnadevaraya; Vijayanagar; Battle of Talikota), Wikipedia (Battle of Raichur; Amuktamalyada; Ashtadiggajas), UNESCO (Group of Monuments at Hampi)."""

LINES = [
("hook_river", "1520। कृष्णा नदी के किनारे दुश्मन की तोपें गरज रही थीं… और राजा की सेना पीछे हटने लगी।", "urgent, tense, close to the mic", 0.15),
("hook_river", "तभी राजा ने वो किया, जो कोई राजा नहीं करता। ख़ुद घोड़े पर चढ़ा… और सबसे आगे निकल पड़ा।", "rising, goosebumps", 0.15),
("hook_river", "उस दिन क्या हुआ? पहले जानिए… ये राजा था कौन।", "intriguing, leave it hanging", 0.25),
("title", "कृष्णदेवराय… विजयनगर का सबसे महान राजा।", "proud, warm", 0.3),
("hampi", "राजधानी हम्पी। एक पुर्तगाली यात्री ने लिखा — ये शहर रोम जितना बड़ा है।", "awe, wonder", 0.15),
("hampi", "और यहाँ के बाज़ारों में हीरे, माणिक और मोती… खुलेआम बिकते थे।", "amazed, a smile in the voice", 0.2),
("king", "पर कृष्णदेवराय सिर्फ़ योद्धा नहीं, कवि भी थे। तेलुगु में ख़ुद लिखी — आमुक्तमाल्यदा।", "admiring", 0.15),
("king", "और उनके दरबार में थे आठ महान कवि… अष्टदिग्गज।", "proud", 0.25),
("raichur", "रायचूर का क़िला बीजापुर के आदिल शाह के पास था। कृष्णदेवराय ने उसे घेर लिया।", "serious, building", 0.15),
("raichur", "आदिल शाह तोपें लेकर पहुँचा। भीषण लड़ाई में… विजयनगर की सेना डगमगाने लगी।", "fast, tense", 0.15),
("raichur", "और तब राजा ख़ुद सबसे आगे! सेना लौटी, पासा पलटा… आदिल शाह भाग खड़ा हुआ, और रायचूर विजयनगर का हो गया!", "rising, triumphant, full power", 0.3),
("tenali", "और हाँ… इन्हीं के दरबार से जुड़े हैं तेनालीराम के मशहूर क़िस्से!", "playful, warm", 0.25),
("twist", "पर उनके जाने के कुछ ही दशक बाद, 1565 में… हम्पी लूटा गया, और जला दिया गया।", "sad, grave", 0.2),
("twist", "आज उसके खंडहर यूनेस्को विश्व धरोहर हैं। पत्थरों में आज भी… वो सुनहरा दौर दिखता है।", "wistful, proud", 0.3),
("end", "हम्पी गए हैं? तो कमेंट में लिखिए — हम्पी। और नहीं गए… तो उस दोस्त को भेजिए, जिसके साथ जाना है!", "warm, friendly", 0.6),
]

SCENE_LEAD = {"hook_river": 0.0}
SCENE_EXTRA = {"title": 0.3}
MUSIC = {"drums": {"raichur": (116, 0.3)}, "pulse": ["hook_river"], "hits": [("hook_river", 1), ("title", 0), ("raichur", 2), ("twist", 0)],
         "rise": [("hook_river", 1), ("raichur", 2)], "quiet": ["twist"]}
GROUPS = [["hook_river", "title", "hampi", "king"], ["raichur", "tenali"], ["twist", "end"]]
GROUP_MOOD = ["a battlefield cold open, then wonder at a golden city",
              "a siege, a wavering army, then a king's charge and triumph",
              "a wistful ending"]
TITLE = "Krishnadevaraya - The Golden Age of Vijayanagara"
FILE_NAME = "16 - Krishnadevaraya - Vijayanagara.mp4"
