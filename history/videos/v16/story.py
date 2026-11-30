"""Video 16 - Krishnadevaraya and Hampi. Loop format (about 50 s): opens on the question the ending answers,
and the last line runs straight into the first, so the Short replays seamlessly.

Hampi "as large as Rome" is from Domingo Paes; the rally at Raichur from Fernao Nunes. Tenali Rama stories are folk tradition.
Sources: Britannica (Krishnadevaraya; Vijayanagar; Battle of Talikota), Wikipedia (Battle of Raichur; Amuktamalyada; Ashtadiggajas), UNESCO (Group of Monuments at Hampi)."""

LINES = [
("hook", "भारत का वो शहर, जो कभी रोम जितना बड़ा था… आज सिर्फ़ खंडहर है।", "intriguing and urgent, starting mid-thought with no breath before, close to the mic", 0.1),
("hampi", "हम्पी। विजयनगर साम्राज्य की राजधानी। एक पुर्तगाली यात्री ने लिखा, ये रोम जितना बड़ा है।", "awe, wonder", 0.1),
("hampi", "और बाज़ारों में हीरे, माणिक और मोती खुलेआम बिकते थे!", "amazed, a smile in the voice", 0.15),
("king", "राजा थे कृष्णदेवराय। योद्धा भी, और कवि भी, तेलुगु में ख़ुद किताब लिखी।", "admiring", 0.1),
("king", "दरबार में आठ महान कवि, अष्टदिग्गज। और तेनालीराम के क़िस्से भी यहीं से जुड़े हैं।", "proud, playful at the end", 0.15),
("raichur", "1520। रायचूर का क़िला बीजापुर के आदिल शाह के पास था। राजा ने उसे घेर लिया।", "serious, building", 0.1),
("raichur", "आदिल शाह तोपें लेकर आया, और विजयनगर की सेना डगमगाने लगी।", "fast, tense", 0.1),
("raichur", "तब राजा ख़ुद घोड़ा दौड़ाकर सबसे आगे! सेना लौटी, और आदिल शाह भाग खड़ा हुआ।", "rising, triumphant, full power", 0.15),
("twist", "पर उनके जाने के कुछ ही दशक बाद, 1565 में, हम्पी महीनों तक लूटा और जलाया गया।", "sad, grave", 0.1),
("twist", "आज बचे हैं, बस ये पत्थर… यूनेस्को विश्व धरोहर।", "wistful", 0.15),
("loop", "और इसीलिए कहते हैं…", "low and knowing, the voice stays up and unfinished as if the sentence carries on", 0.0),
]

SCENE_LEAD = {"hook": 0.0}
SCENE_EXTRA = {"loop": 0.0}
MUSIC = {"drums": {"raichur": (116, 0.3)}, "pulse": ["hook"], "hits": [("hook", 0), ("raichur", 2), ("twist", 0)],
         "rise": [("raichur", 2)], "quiet": ["twist"]}
GROUPS = [["hook", "hampi", "king"], ["raichur"], ["twist", "loop"]]
GROUP_MOOD = ["an intriguing riddle, then wonder at a golden city",
              "a siege, a wavering army, then a king's charge and triumph",
              "a sad fall, wistful ruins, then a low line that runs on"]
TITLE = "Krishnadevaraya - Hampi, the city as large as Rome"
FILE_NAME = "16 - Krishnadevaraya - Vijayanagara.mp4"
