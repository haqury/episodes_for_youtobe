import pathlib
import re
import sys

sys.path.insert(0, "tmp")
from s06_visuals import BASE_PROMPTS, SUBIMAGES, IMAGE_AT_SCENE
from s06_part1 import HOOK_000, SCENES_1_54
from s06_part2 import SCENES_55_108
from s06_part3 import OVERRIDES_109_162

EP_DIR = pathlib.Path("channels/LumaDreamLearnSpanish/playlists/S06_ancient_greece_sanctuary/episodes/EP01_marble_villa_aegean")
SCRIPT_PATH = EP_DIR / "script.md"
VP_PATH = EP_DIR / "visual_prompts.md"

# Parse existing 109..162 from original script.md before overwriting
orig_lines = SCRIPT_PATH.read_text(encoding="utf-8").splitlines()
slot_re = re.compile(r"^\[(\d+)\|(NARRATOR_[^|\]]+)\|([0-9.]+)\]\s*(.*)$")
orig_scenes = {i: {} for i in range(109, 163)}
for l in orig_lines:
    m = slot_re.match(l)
    if not m:
        continue
    sid, sl, txt = int(m.group(1)), m.group(2), m.group(4)
    if 109 <= sid <= 162:
        if sl == "NARRATOR_NATIVE_en":
            orig_scenes[sid]["act_en"] = txt
        elif sl == "NARRATOR_TARGET_es":
            orig_scenes[sid]["tgt_es"] = txt
        elif sl == "NARRATOR_NATIVE_en_translate":
            orig_scenes[sid]["tgt_en"] = txt
    elif 163 + 108 <= sid <= 324:
        s = sid - 162
        if sl == "NARRATOR_NATIVE_en":
            orig_scenes[s]["rec_en"] = txt
        elif sl == "NARRATOR_TARGET_es":
            orig_scenes[s]["rec_es"] = txt
    elif 325 + 108 <= sid <= 486:
        s = sid - 324
        if sl == "NARRATOR_TARGET_es":
            orig_scenes[s]["plot_es"] = txt

for sid, ov in OVERRIDES_109_162.items():
    orig_scenes[sid].update(ov)

ALL_SCENES = {}
ALL_SCENES.update(SCENES_1_54)
ALL_SCENES.update(SCENES_55_108)
ALL_SCENES.update(orig_scenes)

assert len(ALL_SCENES) == 162, f"Expected 162 scenes, got {len(ALL_SCENES)}"

ACT_META = [
    (1, "ACT_1_CYPRESS_PATH", 1, 18),
    (2, "ACT_2_MARBLE_COURTYARD", 19, 36),
    (3, "ACT_3_AEGEAN_LOGGIA", 37, 54),
    (4, "ACT_4_TERRACE_FOUNTAIN", 55, 72),
    (5, "ACT_5_COLONNADE_DAYBED", 73, 90),
    (6, "ACT_6_PILLOWS_AND_MOON", 91, 108),
    (7, "ACT_7_GULF_AND_MOONLIT_TABLE", 109, 126),
    (8, "ACT_8_MIDNIGHT_COLONNADE", 127, 144),
    (9, "ACT_9_AEGEAN_SLUMBER", 145, 162),
]

def image_lines_for(sid: int):
    tag = IMAGE_AT_SCENE.get(sid)
    if not tag:
        return []
    if "." not in tag:
        return [f"[IMAGE|{tag}] {BASE_PROMPTS[tag]}"]
    sub = SUBIMAGES[tag]
    return [
        f"[IMAGE|{tag}] From {sub['whole']}",
        f"KEEP: {sub['keep']}",
        f"CAMERA: {sub['camera']}",
        f"ADD: {sub['add']}",
        f"WHERE: {sub['where']}",
    ]

out = []
out.append("# EPISODE: EP01_marble_villa_aegean")
out.append("# TARGET_LANG: es")
out.append("# NATIVE_LANG: en")
out.append(
    "# BRIEF: Ночная мраморная вилла на берегу Эгейского моря в Древней Греции (~400 г. до н.э.): "
    "сухая кладка паросского мрамора на бронзовых штырях без железных гвоздей и раствора, далёкая лодка "
    "рыбака в бухте и пожилой смотритель у ламп перистиля, кровельные стоки в подземные цистерны, "
    "галечный мозаичный зал на известково-керамическом растворе, высокая морская лоджия с карнизом от "
    "летнего полудня, нижняя садовая терраса с самотёчным источником, плетёное ложе, далёкий залив и "
    "глубокий полуночный сон под шум прибоя. Слова: mármol, mar, noche, luz, columna, jardín, agua, "
    "viento, cielo, estrella, casa, calma, silencio, piedra, lámpara, puerta, cama, aire, luna, suave, "
    "vino, aceituna, golfo, península, oleaje, lira, zócalo, bálsamo, dormirse."
)
out.append("# Оценка хронометража: акты ~95–110 мин, всего речь ~330–360 мин. Остаток до 600 мин — тихий фон.")
out.append("")

for act_num, block_name, start_id, end_id in ACT_META:
    out.append(f"## BLOCK: {block_name}")
    if act_num == 1:
        out.append(f"[000|NARRATOR_NATIVE_en|0.88] {HOOK_000['en']}")
        out.append("[PAUSE|1.5]")
        out.append(f"[000|NARRATOR_NATIVE_en_scene|0.88] {HOOK_000['scene']}")
        out.append("[PAUSE|1.5]")
        out.append(f"[000|NARRATOR_NATIVE_en_lantern|0.88] {HOOK_000['lantern']}")
        out.append("[PAUSE|1.5]")

    en_spd = "0.85" if act_num <= 3 else ("0.82" if act_num <= 6 else "0.80")
    es_spd = "0.78" if act_num <= 3 else "0.75"
    end_pause = "2.0" if act_num >= 7 else "1.5"

    for sid in range(start_id, end_id + 1):
        out.extend(image_lines_for(sid))
        sc = ALL_SCENES[sid]
        out.append(f"[{sid:03d}|NARRATOR_NATIVE_en|{en_spd}] {sc['act_en']}")
        out.append("[PAUSE|1.5]")
        if "tgt_es" in sc:
            out.append(f"[{sid:03d}|NARRATOR_TARGET_es|{es_spd}] {sc['tgt_es']}")
            out.append("[PAUSE|1.5]")
            out.append(f"[{sid:03d}|NARRATOR_NATIVE_en_translate|{en_spd}] {sc['tgt_en']}")
            out.append(f"[PAUSE|{end_pause}]")
    out.append("")

RECALL_BLOCKS = [("RECALL_1", 1, 54), ("RECALL_2", 55, 108), ("RECALL_3", 109, 162)]
for rname, s_start, s_end in RECALL_BLOCKS:
    out.append(f"## BLOCK: {rname}")
    for s in range(s_start, s_end + 1):
        out.extend(image_lines_for(s))
        sc = ALL_SCENES[s]
        rid = s + 162
        out.append(f"[{rid:03d}|NARRATOR_NATIVE_en|0.80] {sc['rec_en']}")
        out.append("[PAUSE|2.0]")
        out.append(f"[{rid:03d}|NARRATOR_TARGET_es|0.75] {sc['rec_es']}")
        out.append("[PAUSE|2.0]")
        out.append(f"[{rid:03d}|NARRATOR_TARGET_es_repeat|0.70] {sc['rec_es']}")
        out.append("[PAUSE|4.0]")
    out.append("")

PLOT_BLOCKS = [("PLOT_TARGET_1", 1, 54), ("PLOT_TARGET_2", 55, 108), ("PLOT_TARGET_3", 109, 162)]
for pname, s_start, s_end in PLOT_BLOCKS:
    out.append(f"## BLOCK: {pname}")
    for s in range(s_start, s_end + 1):
        out.extend(image_lines_for(s))
        sc = ALL_SCENES[s]
        pid = s + 324
        out.append(f"[{pid:03d}|NARRATOR_TARGET_es|0.75] {sc['plot_es']}")
        out.append("[PAUSE|2.5]")
    out.append("")

out.append("## PLAYLIST_SEQUENCE")
out.append("PLAY: ACT_1_CYPRESS_PATH, ACT_2_MARBLE_COURTYARD, ACT_3_AEGEAN_LOGGIA (mode=full, repeat=1)")
out.append("PLAY: ACT_4_TERRACE_FOUNTAIN, ACT_5_COLONNADE_DAYBED, ACT_6_PILLOWS_AND_MOON (mode=full, repeat=1)")
out.append("PLAY: ACT_7_GULF_AND_MOONLIT_TABLE, ACT_8_MIDNIGHT_COLONNADE, ACT_9_AEGEAN_SLUMBER (mode=full, repeat=1)")
out.append("PLAY: RECALL_1, RECALL_2, RECALL_3 (mode=full, repeat=1)")
out.append("PLAY: PLOT_TARGET_1, PLOT_TARGET_2, PLOT_TARGET_3 (mode=full, speed_mult=0.82, repeat=1)")
out.append("")

SCRIPT_PATH.write_text("\n".join(out), encoding="utf-8")

# Build visual_prompts.md
vp_lines = []
for num in sorted(BASE_PROMPTS.keys()):
    vp_lines.append(f"PROMPT: {BASE_PROMPTS[num]}")
    for sub_idx in range(1, 4):
        sid = f"{num}.{sub_idx}"
        sub = SUBIMAGES[sid]
        vp_lines.append(f"SUBIMAGE {sid}: From {sub['whole']}")
        vp_lines.append(f"KEEP: {sub['keep']}")
        vp_lines.append(f"CAMERA: {sub['camera']}")
        vp_lines.append(f"ADD: {sub['add']}")
        vp_lines.append(f"WHERE: {sub['where']}")
vp_lines.append("")
VP_PATH.write_text("\n".join(vp_lines), encoding="utf-8")
print("Wrote script.md and visual_prompts.md successfully.")

# Comprehensive QA Audit
def wc(t):
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9\x27-]+", t))

def scount(t):
    return len([s for s in re.split(r"[.!?]+", t.strip()) if s.strip()])

qa_errors = []
for act_num, bname, s1, s2 in ACT_META:
    tgts = [s for s in range(s1, s2 + 1) if "tgt_es" in ALL_SCENES[s]]
    if act_num <= 3:
        exp = list(range(s1 + 1, s2 + 1, 3))
        if tgts != exp:
            qa_errors.append(f"ACT_{act_num} targets {tgts} != {exp}")
    else:
        if not (6 <= len(tgts) <= 8):
            qa_errors.append(f"ACT_{act_num} target count {len(tgts)}")

    for s in range(s1, s2 + 1):
        d = ALL_SCENES[s]
        w_ae, sc_ae = wc(d["act_en"]), scount(d["act_en"])
        if not (55 <= w_ae <= 70): qa_errors.append(f"ID {s:03d} act_en words={w_ae}")
        if not (4 <= sc_ae <= 5): qa_errors.append(f"ID {s:03d} act_en sents={sc_ae}")
        if ":" in d["act_en"] or ";" in d["act_en"] or "suddenly" in d["act_en"].lower():
            qa_errors.append(f"ID {s:03d} act_en forbidden punct/word")

        if "tgt_es" in d:
            wt, st = wc(d["tgt_es"]), scount(d["tgt_es"])
            if act_num <= 3 and not (4 <= wt <= 7):
                qa_errors.append(f"ID {s:03d} tgt_es words={wt}: {d['tgt_es']}")
            if act_num >= 4 and not (1 <= st <= 2):
                qa_errors.append(f"ID {s:03d} tgt_es sents={st}")

        w_re, sc_re = wc(d["rec_en"]), scount(d["rec_en"])
        w_rs, sc_rs = wc(d["rec_es"]), scount(d["rec_es"])
        if not (25 <= w_re <= 35): qa_errors.append(f"RECALL {s+162} rec_en words={w_re}")
        if not (2 <= sc_re <= 3): qa_errors.append(f"RECALL {s+162} rec_en sents={sc_re}")
        if not (25 <= w_rs <= 40): qa_errors.append(f"RECALL {s+162} rec_es words={w_rs}")
        if not (4 <= sc_rs <= 5): qa_errors.append(f"RECALL {s+162} rec_es sents={sc_rs}")

        for fld in ("rec_en", "rec_es", "plot_es"):
            if ":" in d[fld] or ";" in d[fld]:
                qa_errors.append(f"ID {s:03d} {fld} has : or ;")
        for fld in ("rec_es", "plot_es"):
            sents_es = [x.strip() for x in re.split(r"[.!?]+", d[fld]) if x.strip()]
            tu_cnt = len(re.findall(r"\btú\b", d[fld].lower()))
            if tu_cnt > 1:
                qa_errors.append(f"ID {s:03d} {fld} tú count={tu_cnt}")
            if re.search(r"\b(como si|para que|antes de que|sin que)\b", d[fld], re.I):
                qa_errors.append(f"ID {s:03d} {fld} subjunctive trigger")
            if re.search(r"\btoda el agua\b", d[fld], re.I):
                qa_errors.append(f"ID {s:03d} {fld} toda el agua")
            if re.search(r"\b(fuera de|de fuera|hacia fuera)\b", d[fld], re.I):
                qa_errors.append(f"ID {s:03d} {fld} fuera calque")

brief_words = ["mármol", "mar", "noche", "luz", "columna", "jardín", "agua", "viento", "cielo", "estrella", "casa", "calma", "silencio", "piedra", "lámpara", "puerta", "cama", "aire", "luna", "suave", "vino", "aceituna", "golfo", "península", "oleaje", "lira", "zócalo", "bálsamo", "dormirse"]
act_es_all = " ".join(ALL_SCENES[s]["tgt_es"].lower() for s in ALL_SCENES if "tgt_es" in ALL_SCENES[s])
missing_bw = [w for w in brief_words if w not in act_es_all]
if missing_bw:
    qa_errors.append(f"Missing brief words in ACT TARGET_ES: {missing_bw}")

print(f"QA ERRORS: {len(qa_errors)}")
for e in qa_errors:
    print(" ", e)
