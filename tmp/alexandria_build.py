#!/usr/bin/env python3
"""Build and validate S07/EP02_library_of_alexandria script.md and visual_prompts.md."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from alexandria_images import BASE_IMAGES, SUBIMAGES
from alexandria_part1 import HOOK_000, SCENES_1_54
from alexandria_part2 import SCENES_55_108
from alexandria_part3 import SCENES_109_162

EP_DIR = (
    ROOT
    / "channels"
    / "LumaDreamLearnSpanish"
    / "playlists"
    / "S07_nights_of_ancient_egypt"
    / "episodes"
    / "EP02_library_of_alexandria"
)
S07_EPISODES_DIR = EP_DIR.parent

ALL_SCENES = SCENES_1_54 + SCENES_55_108 + SCENES_109_162
assert len(ALL_SCENES) == 162, f"Expected 162 scenes, got {len(ALL_SCENES)}"

ACT_NAMES = [
    "ACT_1_PORTICO_APPROACH",
    "ACT_2_HALL_OF_SCROLLS",
    "ACT_3_RAINY_PERISTYLE",
    "ACT_4_SCHOLAR_ALCOVE_STUDY",
    "ACT_5_CEDAR_GALLERY_REST",
    "ACT_6_LAMPS_DIMMING_LOW",
    "ACT_7_WARM_LINEN_SILENCE",
    "ACT_8_CLEARING_NIGHT_RAIN",
    "ACT_9_STARLIGHT_IN_ALEXANDRIA",
]

# Pre-index BASE_IMAGES and SUBIMAGES by scene id
BASE_BY_SID = {sid: (img_num, desc) for img_num, (sid, desc) in BASE_IMAGES.items()}
SUB_BY_SID: dict[int, list[tuple[str, int, str, str, str, str]]] = {}
for sub_id, (sid, base_num, keep, camera, add, where) in SUBIMAGES.items():
    SUB_BY_SID.setdefault(sid, []).append((sub_id, base_num, keep, camera, add, where))


def image_lines_for_scene(sid: int) -> list[str]:
    lines: list[str] = []
    if sid in BASE_BY_SID:
        img_num, desc = BASE_BY_SID[sid]
        lines.append(f"[IMAGE|{img_num:02d}] {desc}")
    for sub_id, base_num, keep, camera, add, where in SUB_BY_SID.get(sid, []):
        lines.append(f"[IMAGE|{sub_id}] From {base_num:02d}")
        lines.append(f"KEEP: {keep}")
        lines.append(f"CAMERA: {camera}")
        lines.append(f"ADD: {add}")
        lines.append(f"WHERE: {where}")
    return lines


def build_script_lines() -> list[str]:
    out: list[str] = [
        "# EPISODE: EP02_library_of_alexandria",
        "# TARGET_LANG: es",
        "# NATIVE_LANG: en",
        "# BRIEF: Художественная реконструкция Великой Александрийской библиотеки в эллинистическом Египте (~245 до н. э.) во время мягкого средиземноморского дождя: путь от дождливой известняковой площади мимо стражника под портиком и тихого писца внутрь кедровых галерей, где бесчисленные папирусные свитки (позднее античное предание говорит о 500 000) хранятся в льняных чехлах с кедровыми бирками-силлибами и 120-томным каталогом «Пинакес» Каллимаха, к тихой нише отдыха и ясному звёздному небу. Слова: книга, свиток, дождь, свет, тишина, дерево, ночь.",
        "# Оценка хронометража: акты ~95–110 мин, всего речь ~330–360 мин. Остаток до 600 мин — тихий фон на сборке.",
        "",
    ]

    # Pass 1: ACT_1..ACT_9
    for act_idx, act_name in enumerate(ACT_NAMES):
        out.append(f"## BLOCK: {act_name}")
        if act_idx == 0:
            out.extend([
                f"[000|NARRATOR_NATIVE_en|0.88] {HOOK_000[0]}",
                "[PAUSE|1.5]",
                f"[000|NARRATOR_NATIVE_en_scene|0.88] {HOOK_000[1]}",
                "[PAUSE|1.5]",
                f"[000|NARRATOR_NATIVE_en_lantern|0.88] {HOOK_000[2]}",
                "[PAUSE|1.5]",
            ])

        native_speed = "0.85" if act_idx < 3 else ("0.82" if act_idx < 6 else "0.80")
        target_speed = "0.78" if act_idx < 3 else "0.75"
        end_pause = "[PAUSE|1.5]" if act_idx < 6 else "[PAUSE|2.0]"

        start_sid = act_idx * 18 + 1
        end_sid = start_sid + 18
        for sid, act_en, tgt_es, tr_en, _, _, _ in ALL_SCENES[start_sid - 1 : end_sid - 1]:
            out.extend(image_lines_for_scene(sid))
            out.append(f"[{sid:03d}|NARRATOR_NATIVE_en|{native_speed}] {act_en}")
            out.append("[PAUSE|1.5]")
            if tgt_es is not None:
                assert tr_en is not None, f"Missing translate_en for scene {sid}"
                out.append(f"[{sid:03d}|NARRATOR_TARGET_es|{target_speed}] {tgt_es}")
                out.append("[PAUSE|1.5]")
                out.append(f"[{sid:03d}|NARRATOR_NATIVE_en_translate|{native_speed}] {tr_en}")
                out.append(end_pause)
        out.append("")

    # Pass 2: RECALL_1..RECALL_3 (IDs 163..324)
    for r_idx in range(3):
        out.append(f"## BLOCK: RECALL_{r_idx + 1}")
        chunk = ALL_SCENES[r_idx * 54 : (r_idx + 1) * 54]
        for sid, _, _, _, rec_en, rec_es, _ in chunk:
            rid = sid + 162
            out.extend(image_lines_for_scene(sid))
            out.append(f"[{rid:03d}|NARRATOR_NATIVE_en|0.80] {rec_en}")
            out.append("[PAUSE|2.0]")
            out.append(f"[{rid:03d}|NARRATOR_TARGET_es|0.75] {rec_es}")
            out.append("[PAUSE|2.0]")
            out.append(f"[{rid:03d}|NARRATOR_TARGET_es_repeat|0.70] {rec_es}")
            out.append("[PAUSE|4.0]")
        out.append("")

    # Pass 3: PLOT_TARGET_1..PLOT_TARGET_3 (IDs 325..486)
    for p_idx in range(3):
        out.append(f"## BLOCK: PLOT_TARGET_{p_idx + 1}")
        chunk = ALL_SCENES[p_idx * 54 : (p_idx + 1) * 54]
        for sid, _, _, _, _, _, plot_es in chunk:
            pid = sid + 324
            out.extend(image_lines_for_scene(sid))
            out.append(f"[{pid:03d}|NARRATOR_TARGET_es|0.75] {plot_es}")
            out.append("[PAUSE|2.5]")
        out.append("")

    # PLAYLIST_SEQUENCE (5 lines)
    out.extend([
        "## PLAYLIST_SEQUENCE",
        f"PLAY: {ACT_NAMES[0]}, {ACT_NAMES[1]}, {ACT_NAMES[2]} (mode=full, repeat=1)",
        f"PLAY: {ACT_NAMES[3]}, {ACT_NAMES[4]}, {ACT_NAMES[5]} (mode=full, repeat=1)",
        f"PLAY: {ACT_NAMES[6]}, {ACT_NAMES[7]}, {ACT_NAMES[8]} (mode=full, repeat=1)",
        "PLAY: RECALL_1, RECALL_2, RECALL_3 (mode=full, repeat=1)",
        "PLAY: PLOT_TARGET_1, PLOT_TARGET_2, PLOT_TARGET_3 (mode=full, speed_mult=0.82, repeat=1)",
        "",
    ])
    return out


def build_visual_prompts_lines() -> list[str]:
    lines: list[str] = []
    subs_by_base: dict[int, list[tuple[str, str, str, str, str]]] = {}
    for sub_id in sorted(SUBIMAGES):
        _sid, base_num, keep, camera, add, where = SUBIMAGES[sub_id]
        subs_by_base.setdefault(base_num, []).append((sub_id, keep, camera, add, where))

    for img_num in sorted(BASE_IMAGES):
        _sid, desc = BASE_IMAGES[img_num]
        lines.append(f"PROMPT: {desc}, 16:9, no text")
        for sub_id, keep, camera, add, where in subs_by_base.get(img_num, []):
            lines.append(f"SUBIMAGE {sub_id}: From {img_num:02d}")
            lines.append(f"KEEP: {keep}")
            lines.append(f"CAMERA: {camera}")
            lines.append(f"ADD: {add}")
            lines.append(f"WHERE: {where}")
    lines.append("")
    return lines


def qa_validate(script_lines: list[str]) -> list[str]:
    errors: list[str] = []

    def sents(txt: str) -> list[str]:
        return [s.strip() for s in re.split(r"[.!?]+", txt) if s.strip()]

    def words(txt: str) -> list[str]:
        return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ'-]+", txt)

    # Load sibling S07 targets for dedup
    s07_tgts: set[str] = set()
    for p in sorted(S07_EPISODES_DIR.glob("*/script.md")):
        if p.parent.name == "EP02_library_of_alexandria":
            continue
        txt = p.read_text(encoding="utf-8")
        for m in re.findall(r"^\[\d{3}\|NARRATOR_TARGET_es\|[^\]]+\]\s*(.+)$", txt, re.M):
            s07_tgts.add(m.strip().lower())

    speech_pat = re.compile(r"^\[(\d{3})\|([^|]+)\|([^\]]+)\]\s*(.+)$")
    ids_seen: list[int] = []
    block_counts: dict[str, int] = {}
    current_block = None
    act_target_counts: dict[str, int] = {}

    # BRIEF: книга, свиток, дождь, свет, тишина, дерево, ночь
    brief_words_found = {
        "libro": False,
        "rollo/papiro": False,
        "lluvia": False,
        "luz": False,
        "silencio": False,
        "madera/árbol": False,
        "noche": False,
    }

    for line in script_lines:
        if line.startswith("## BLOCK: "):
            current_block = line.split("## BLOCK: ", 1)[1].strip()
            block_counts[current_block] = 0
            continue
        m = speech_pat.match(line)
        if not m:
            continue
        sid = int(m.group(1))
        slot = m.group(2)
        text = m.group(4)
        ids_seen.append(sid)

        if current_block and current_block.startswith("ACT_") and slot == "NARRATOR_NATIVE_en" and sid > 0:
            block_counts[current_block] += 1
        elif current_block and current_block.startswith("RECALL_") and slot == "NARRATOR_NATIVE_en":
            block_counts[current_block] += 1
        elif current_block and current_block.startswith("PLOT_TARGET_") and slot == "NARRATOR_TARGET_es":
            block_counts[current_block] += 1

        if current_block and current_block.startswith("ACT_") and slot == "NARRATOR_TARGET_es":
            act_target_counts[current_block] = act_target_counts.get(current_block, 0) + 1
            low = text.lower()
            if re.search(r"\blibros?\b", low):
                brief_words_found["libro"] = True
            if re.search(r"\b(rollos?|papiros?|pergaminos?)\b", low):
                brief_words_found["rollo/papiro"] = True
            if re.search(r"\blluvias?\b", low):
                brief_words_found["lluvia"] = True
            if re.search(r"\bluz\b", low):
                brief_words_found["luz"] = True
            if re.search(r"\bsilencios?\b", low):
                brief_words_found["silencio"] = True
            if re.search(r"\b(madera|árbol|árboles)\b", low):
                brief_words_found["madera/árbol"] = True
            if re.search(r"\bnoches?\b", low):
                brief_words_found["noche"] = True

        for ch in (":", ";", "?", "¿"):
            if ch in text:
                errors.append(f"TTS punctuation '{ch}' at {sid:03d} {slot}")
        if "suddenly" in text.lower():
            errors.append(f"Forbidden word 'suddenly' at {sid:03d} {slot}")

    for a, b in zip(ids_seen, ids_seen[1:]):
        if b < a:
            errors.append(f"Non-monotonic ID: {a} -> {b}")

    for act in ACT_NAMES:
        if block_counts.get(act) != 18:
            errors.append(f"{act} scene count {block_counts.get(act)} != 18")
        tc = act_target_counts.get(act, 0)
        if act in ACT_NAMES[:3] and tc != 6:
            errors.append(f"{act} target count {tc} != 6")
        if act in ACT_NAMES[3:] and not (6 <= tc <= 8):
            errors.append(f"{act} target count {tc} not in 6..8")

    for r in ["RECALL_1", "RECALL_2", "RECALL_3"]:
        if block_counts.get(r) != 54:
            errors.append(f"{r} count {block_counts.get(r)} != 54")
    for p in ["PLOT_TARGET_1", "PLOT_TARGET_2", "PLOT_TARGET_3"]:
        if block_counts.get(p) != 54:
            errors.append(f"{p} count {block_counts.get(p)} != 54")

    for k, ok in brief_words_found.items():
        if not ok:
            errors.append(f"BRIEF word '{k}' missing in ACT_1..ACT_9 NARRATOR_TARGET_es")

    tu_pat = re.compile(r"\btú\b", re.IGNORECASE)
    bad_grammar_pat = re.compile(
        r"(?:\by\s*[.,]|\by\s+(?:de|sobre|a|con)\b|\b(?:fuera de|toda el agua|como si|para que|antes de que|sin que|hasta que|cuando llega|calmo descansa|aceite tibia|dejas mirar|dejas cerrar|tan como lana|casi invisible|el aire limpio todo el cuerpo|pertenece c[oó]moda|luce mansa|cero fuerza|pies de bronce|muy c[oó]modo|buen consejo|fil[oó]sofo|meditar|regalo valioso|cultura del mundo|coraz[oó]n cansado|es cierto que|un [aá]rbol|rollos de madera|Afuera el agua oscura)\b)",
        re.IGNORECASE,
    )
    bad_hist_pat = re.compile(
        r"\b(?:five hundred thousand|half a million|hundred thousand|hundreds of thousands|medio mill[oó]n|cientos de miles|decree|decreto|port inspectors|every incoming|salted|salt crystals|aceite dorado con sal|lleva cristales de sal|\bSiena\b|obelisk|obelisco|iron-gall|porcelain|porcelana|\boak\b|\broble\b|bamboo|bamb[uú]|foam)\b",
        re.IGNORECASE,
    )
    bad_en_pat = re.compile(
        r"\b(?:rests complete|settles complete|arrives complete|arrives friendly|effortless overhead|lifts zero hurry|keeps the hall friendly|fills your chest slowly|voice onto cream|resting pulse|holds steady care|bolster foam|blanket air|clear clearing|boneless|stays soft pleasant ease|time grows softly wide|you sink effortlessly|you belong easily|everything feels utterly kind|you stay utterly relaxed|comfort never wavers|time pauses silently|cosmic ease|nature rests evenly asleep|time becomes wide and light|sleep stands wide open|night cradles you cleanly|stillness reigns complete|smooth\.\s*Cool foreheads)\b|\.\s*Resting rolled translations",
        re.IGNORECASE,
    )
    imp_es_pat = re.compile(
        r"(?:^|[.!?]\s+)(?:Cierra|Duerme|Descansa|Abre|Respira|Siente|Mira|Deja|Permite|Sigue)\b"
    )
    # Past / subjunctive verb heuristic excluding known allowed nouns/adj/adverbs
    allowed_non_past = {
        "día", "guía", "guían", "geometría", "poesía", "mía", "todavía", "sabiduría",
        "armonía", "energía", "compañía", "galería", "ceremonia", "alegría",
        "fantasía", "melodía", "astronomía", "filosofía", "cercanía", "lejanía",
        "maestría", "cortesía", "celosía", "lencería", "caligrafía", "alejandría",
        "fría", "vacía", "envía", "para", "clara", "lámpara", "cuchara", "cara",
        "base", "frase", "separa", "separan", "repara", "ampara", "declara", "aclara", "enfría",
        "viste", "existe", "últimos", "racimos", "compara", "comparan", "siene", "cómodamente", "vara",
    }
    past_subj_pat = re.compile(
        r"\b\w+(?:ó|aste|ieron|aron|eron|iste|imos|aba|aban|ía|ían|iera|ieran|iese|iesen|ara|aran|ase|asen)\b",
        re.IGNORECASE,
    )

    for sid, act_en, tgt_es, tr_en, rec_en, rec_es, plot_es in ALL_SCENES:
        ae_s = sents(act_en)
        ae_w = len(words(act_en))
        if not (55 <= ae_w <= 70) or not (4 <= len(ae_s) <= 5):
            errors.append(f"ACT_EN {sid:03d}: w={ae_w}, s={len(ae_s)}")
        if len(ae_s) >= 2:
            sw = {"the", "a", "an", "and", "of", "in", "to", "your", "with", "on", "at", "is", "it"}
            w1 = set(words(ae_s[-2].lower())) - sw
            w2 = set(words(ae_s[-1].lower())) - sw
            if w1 and w2 and len(w1 & w2) / min(len(w1), len(w2)) >= 0.7:
                errors.append(f"ACT_EN {sid:03d} duplicate tail overlap: {ae_s[-2]} // {ae_s[-1]}")

        re_s = sents(rec_en)
        re_w = len(words(rec_en))
        if not (25 <= re_w <= 35) or not (2 <= len(re_s) <= 3):
            errors.append(f"REC_EN {sid:03d}: w={re_w}, s={len(re_s)}")
        for rs_idx, rs_part in enumerate(re_s):
            if re.match(r"^(?:Looking|Descending|Wrapping|Stirring|Setting|Slipping|Rolling|Resting|Leaving|Shrinking|Letting|Purple|Lotus|Bitter|Silent|Cool)\b", rs_part) and "," not in rs_part and not re.search(r"\b(?:wait|quiet|soothe|bring|fold|set|slip|roll|rest|burn|ease|shine|gleam|turn|melt|keeps?|steadies|drifts|enters|stays?)\b", rs_part):
                errors.append(f"REC_EN {sid:03d}[{rs_idx}] possible fragment: {rs_part}")

        rs_s = sents(rec_es)
        rs_w = len(words(rec_es))
        if not (25 <= rs_w <= 40) or not (4 <= len(rs_s) <= 5):
            errors.append(f"REC_ES {sid:03d}: w={rs_w}, s={len(rs_s)}")

        ps_s = sents(plot_es)
        if not (3 <= len(ps_s) <= 5):
            errors.append(f"PLOT_ES {sid:03d}: s={len(ps_s)}")

        if len(tu_pat.findall(rec_es)) > 1:
            errors.append(f"REC_ES {sid:03d}: too many 'tú' ({len(tu_pat.findall(rec_es))})")
        if len(tu_pat.findall(plot_es)) > 1:
            errors.append(f"PLOT_ES {sid:03d}: too many 'tú' ({len(tu_pat.findall(plot_es))})")

        for lbl, en_txt in [("act_en", act_en), ("rec_en", rec_en)]:
            m_en = bad_en_pat.search(en_txt)
            if m_en:
                errors.append(f"EN style/grammar hit in {sid:03d} {lbl}: {m_en.group(0)}")
            m_hist_en = bad_hist_pat.search(en_txt)
            if m_hist_en:
                errors.append(f"Hist/material hit in {sid:03d} {lbl}: {m_hist_en.group(0)}")

        for lbl, es_txt in [("tgt", tgt_es or ""), ("rec_es", rec_es), ("plot_es", plot_es)]:
            m_bad = bad_grammar_pat.search(es_txt)
            if m_bad:
                errors.append(f"Grammar/calque hit in {sid:03d} {lbl}: {m_bad.group(0)}")
            m_hist_es = bad_hist_pat.search(es_txt)
            if m_hist_es:
                errors.append(f"Hist/material hit in {sid:03d} {lbl}: {m_hist_es.group(0)}")
            m_imp = imp_es_pat.search(es_txt)
            if m_imp:
                errors.append(f"Imperative hit in {sid:03d} {lbl}: {m_imp.group(0).strip()}")
            for hit in past_subj_pat.findall(es_txt):
                if hit.lower() not in allowed_non_past:
                    errors.append(f"Past/subj verb hit in {sid:03d} {lbl}: {hit}")

        if sid <= 54 and sid % 3 == 2:
            if not tgt_es or not (4 <= len(words(tgt_es)) <= 7):
                errors.append(f"ACT_1-3 target {sid:03d} invalid length: {tgt_es}")
        elif sid <= 54 and tgt_es is not None:
            errors.append(f"ACT_1-3 target {sid:03d} unexpected")

        if tgt_es and tgt_es.strip().lower() in s07_tgts:
            errors.append(f"Duplicate target vs S07 siblings at {sid:03d}: {tgt_es}")

    # Check all 12 base images and 36 subimages appear 3 times in script (ACT, RECALL, PLOT_TARGET)
    joined = "\n".join(script_lines)
    for num in [f"{i:02d}" for i in range(1, 13)]:
        cnt = len(re.findall(rf"^\[IMAGE\|{num}\] ", joined, flags=re.MULTILINE))
        if cnt != 3:
            errors.append(f"[IMAGE|{num}] count {cnt} != 3")
        for sub_idx in (1, 2, 3):
            sub_id = f"{num}.{sub_idx}"
            scnt = len(re.findall(rf"^\[IMAGE\|{re.escape(sub_id)}\] From {num}$", joined, flags=re.MULTILINE))
            if scnt != 3:
                errors.append(f"[IMAGE|{sub_id}] count {scnt} != 3")

    return errors


def main() -> int:
    script_lines = build_script_lines()
    vp_lines = build_visual_prompts_lines()
    errors = qa_validate(script_lines)
    if errors:
        print(f"QA ERRORS FOUND ({len(errors)}):")
        for e in errors:
            print(" -", e)
        return 1

    (EP_DIR / "script.md").write_text("\n".join(script_lines), encoding="utf-8")
    (EP_DIR / "visual_prompts.md").write_text("\n".join(vp_lines), encoding="utf-8")
    print("SUCCESS: Wrote script.md and visual_prompts.md with 0 QA errors.")
    print(f"Total script lines: {len(script_lines)}, visual_prompts lines: {len(vp_lines)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
