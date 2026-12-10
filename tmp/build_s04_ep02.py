#!/usr/bin/env python3
"""Build and validate S04/EP02_arcane_library_candles script.md and visual_prompts.md."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_s04_ep02_data1 import SCENES_1_54
from build_s04_ep02_data2 import SCENES_55_108
from build_s04_ep02_data3 import SCENES_109_162

EP_DIR = (
    ROOT
    / "channels"
    / "LumaDreamLearnSpanish"
    / "playlists"
    / "S04_cozy_fantasy_magic"
    / "episodes"
    / "EP02_arcane_library_candles"
)

ALL_SCENES = SCENES_1_54 + SCENES_55_108 + SCENES_109_162
assert len(ALL_SCENES) == 162, f"Expected 162 scenes, got {len(ALL_SCENES)}"

ACT_NAMES = [
    "ACT_1_THE_TOWER_THRESHOLD",
    "ACT_2_THE_CANDLELIT_AISLES",
    "ACT_3_THE_FLOATING_SCROLLS",
    "ACT_4_THE_HIGH_READING_ALCOVE",
    "ACT_5_PAGES_AND_STARLIGHT",
    "ACT_6_CANDLES_LOW_AND_REST",
    "ACT_7_EMBER_DUSK_AND_BREATH",
    "ACT_8_THE_STARRY_WINDOW",
    "ACT_9_DEEP_NIGHT_STILLNESS",
]

# 12 WHOLE images: 6 in ACT_1-ACT_2 (001, 006, 012, 019, 025, 031), 6 in ACT_3-ACT_8 (037, 055, 073, 091, 109, 127)
# Keep 01-03 compatible with existing images/01.jpg - 03.jpg; 04, 07, 08, 10 match previous 04..07 style.
WHOLE_PROMPTS = {
    1: (
        "01",
        "First-person night view of a pale stone courtyard and tall arched oak library door under clear autumn stars with warm amber light in upper tower windows, no people",
    ),
    6: (
        "02",
        "First-person night view of a broad curved stone spiral staircase with a dark walnut handrail and woven wool runner lit by warm brass sconces in a stone tower, no people",
    ),
    12: (
        "03",
        "First-person night view inside a grand circular arcane library with tall oak bookcases, wool carpet, warm beeswax candles in brass holders, and faint floating scrolls overhead, no people",
    ),
    19: (
        "04",
        "First-person night view down a curved oak library aisle lined with tall bookshelves, brass candle brackets inside clear glass, crimson wool carpet, and a hooked oak rolling ladder on an upper brass rail, no people",
    ),
    25: (
        "05",
        "First-person night view inside a quiet arched library side chamber beneath a midnight-blue dome painted with pale gold constellations, curved oak desk, amber box, and sealed glass inkwells in warm candlelight, no people",
    ),
    31: (
        "06",
        "First-person night view of a carved stone arch with resting owls framing an eastern stairwell landing, warm brass sconces, and a tall oak lectern holding an open illustrated herbal, no people",
    ),
    37: (
        "07",
        "First-person night view along a high wooden balcony with pale cream parchment scrolls tied in silk ribbons hovering gently beside carved oak shelves under warm candlelight, no people",
    ),
    55: (
        "08",
        "First-person night view inside a cozy top tower reading sanctuary with a low stone hearth fire, a deep green velvet armchair with cream wool blanket, a stoneware teapot, and starlit mountains through a tall arched window, no people",
    ),
    73: (
        "09",
        "First-person night view beside a plush green velvet armchair showing dimming cream candles inside crystal chimneys on an oak desk, closed stoneware teapot, tiny brass hourglass, and starry mountains through leaded glass, no people",
    ),
    91: (
        "10",
        "First-person late night view of one lone candle burning softly inside crystal glass beside a closed leather book, glowing hearth ash, and quiet dark oak bookshelves under starlight, no people",
    ),
    109: (
        "11",
        "First-person midnight view inside the quiet tower sanctuary showing one fading golden flame inside crystal glass, white hearth ash over faint rose embers, and warm shadowed wool rug beside the velvet armchair, no people",
    ),
    127: (
        "12",
        "First-person late midnight view through a tall leaded arched tower window overlooking snow-frosted pine mountains and clear constellations under pure silver starlight, extinguished crystal candle chimneys on dark walnut desk, no people",
    ),
}

# 36 SUBIMAGEs (3 per WHOLE image, strictly referencing From XX)
SUBIMAGES = {
    2: {
        "id": "01.1",
        "from": "01",
        "keep": "pale stone courtyard flagstones, tall arched oak library door, carved stone doorway arch, dark cypress trees, lit upper tower windows, clear autumn stars, same oil painting brushwork and candlelight, no text",
        "camera": "pan left 6%",
        "add": "elderly hooded archivist mage seen softly from behind tending a glowing brass wall sconce along the far colonnade",
        "where": "left shadowed stone colonnade edge beside the outer wall, never covering the arched oak door or lit upper tower windows",
    },
    3: {
        "id": "01.2",
        "from": "01",
        "keep": "tall arched oak library door planks, iron studs, carved stone arch, pale courtyard flagstones, upper warm tower windows, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 14%",
        "add": "heavy antique brass key resting inside the iron keyhole plate",
        "where": "oak door lock face near center right of the planks, never covering the upper carved arch or starry sky",
    },
    4: {
        "id": "01.3",
        "from": "01",
        "keep": "arched oak library doorway, carved limestone frame, dark cypress silhouettes, upper lit tower windows, courtyard flagstones, same oil painting brushwork and candlelight, no text",
        "camera": "tilt up 8%",
        "add": "warm honey-colored candlelight spilling smoothly across the threshold flagstones from the slightly ajar oak door",
        "where": "lower stone porch step directly beneath the arched oak doorway, never covering the carved arch top or autumn stars",
    },
    7: {
        "id": "02.1",
        "from": "02",
        "keep": "curved limestone spiral staircase, pale hollowed treads, dark walnut handrail, narrow woven wool stair runner, warm brass wall sconces, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 10%",
        "add": "none",
        "where": "none",
    },
    8: {
        "id": "02.2",
        "from": "02",
        "keep": "curved stone spiral staircase, polished dark walnut handrail, woven wool runner, warm brass sconces, curved tower masonry, same oil painting brushwork and candlelight, no text",
        "camera": "pan left 8%",
        "add": "narrow arched window cut deep into the stone wall showing frosty silver meadows under moonlight",
        "where": "left curved limestone wall bay beside the brass sconce, never covering the walnut handrail or wool stair runner",
    },
    10: {
        "id": "02.3",
        "from": "02",
        "keep": "spiral stone staircase curve, dark walnut handrail, narrow woven wool runner, glowing brass wall sconces, curved stone wall, same oil painting brushwork and candlelight, no text",
        "camera": "tilt down 8%",
        "add": "quiet bronze bowl holding smooth river quartz pebbles and dried bay leaves on a recessed stone landing ledge",
        "where": "lower right landing stone shelf beside the outer wall curve, never covering the central wool runner or walnut rail",
    },
    14: {
        "id": "03.1",
        "from": "03",
        "keep": "grand circular library oak bookcases, crimson-and-indigo wool carpet, warm brass beeswax candle holders, faint overhead floating scrolls, circular balconies, same oil painting brushwork and candlelight, no text",
        "camera": "pan right 8%",
        "add": "curved oak bench inlaid with mother-of-pearl stars and Aurelius the grey library cat curled peacefully beside a dark velvet cushion",
        "where": "lower right foreground edge along the carpet border, never covering the tall bookcases, central aisle, or overhead scrolls",
    },
    15: {
        "id": "03.2",
        "from": "03",
        "keep": "tall circular oak bookcases with emerald and burgundy spines, cedar dividers, crimson wool carpet, warm beeswax candles in brass holders, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 12%",
        "add": "slender brass candlestick resting calmly on a low reading table corner beside stacked leather volumes",
        "where": "foreground left beside the nearest oak shelf pillar, never covering the gold-stamped book spines or central aisle",
    },
    17: {
        "id": "03.3",
        "from": "03",
        "keep": "grand circular oak bookcases, upper circular wooden balconies, warm beeswax candle glow, crimson wool carpet below, same oil painting brushwork and candlelight, no text",
        "camera": "tilt up 10%",
        "add": "single rolled cream parchment scroll descending slowly in a gentle spiral toward a low oak lectern",
        "where": "upper central open air below dark ceiling ribs, never covering the circular balconies or tall bookshelves",
    },
    21: {
        "id": "04.1",
        "from": "04",
        "keep": "curved oak library aisle, tall bookshelves, brass candle brackets inside clear blown glass, crimson wool carpet, hooked oak rolling ladder on brass rail, same oil painting brushwork and candlelight, no text",
        "camera": "tilt up 8%",
        "add": "distant hooded apprentice archivist seen softly from behind tucking a silk-tied scroll into a high cedar cubby",
        "where": "far upper wooden balcony railing beside the brass rail, never covering the rolling ladder rungs, lower shelves, or aisle carpet",
    },
    22: {
        "id": "04.2",
        "from": "04",
        "keep": "curved oak library aisle, tall bookcases, clear blown-glass candle brackets, crimson wool carpet, upper rolling ladder, same oil painting brushwork and candlelight, no text",
        "camera": "pan right 6%",
        "add": "slender marble pedestal holding an open porcelain bowl filled with dried lavender blossoms and crushed cedarwood",
        "where": "foreground right corner beside the carved oak shelf trim, never covering the central crimson carpet or brass candle brackets",
    },
    24: {
        "id": "04.3",
        "from": "04",
        "keep": "curved oak bookcases, clear blown-glass candle brackets, crimson wool carpet, upper rolling oak ladder, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 10%",
        "add": "recessed antique oak table holding brass scales, smooth sapphire pebbles, and sealed blue and emerald glass inkwells",
        "where": "lower left arched shelf recess beside the aisle bend, never covering the central wool carpet or blown-glass sconces",
    },
    26: {
        "id": "05.1",
        "from": "05",
        "keep": "midnight-blue domed ceiling painted with pale gold constellations, curved oak desk, amber box, sealed glass inkwells, warm candlelight, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 12%",
        "add": "ivory paper knife resting cleanly beside a closed dove-gray leather volume on the oak desk",
        "where": "center foreground rim of the curved oak desk, never covering the amber-inlaid box, sealed inkwells, or painted star dome",
    },
    28: {
        "id": "05.2",
        "from": "05",
        "keep": "midnight-blue painted constellation dome, curved oak desk, amber box, sealed inkwells, carved oak archway trim, same oil painting brushwork and candlelight, no text",
        "camera": "pan left 8%",
        "add": "miniature motionless clockwork moon crafted from brushed brass and pale mother-of-pearl inside a carved shelf niche",
        "where": "left corner oak shelf niche beside the low archway, never covering the painted star dome or curved desk center",
    },
    30: {
        "id": "05.3",
        "from": "05",
        "keep": "midnight-blue ceiling dome with gold constellations, curved oak desk, amber box, sealed glass inkwells, warm amber lighting, same oil painting brushwork and candlelight, no text",
        "camera": "pan right 8%",
        "add": "deep plum velvet cushioned window seat beside a low ash-topped glowing brazier and frosted hills through leaded panes",
        "where": "far right stone window bay past the oak desk border, never covering the painted constellation ceiling or closed gray book",
    },
    32: {
        "id": "06.1",
        "from": "06",
        "keep": "carved stone arch with resting owls, eastern stairwell landing, warm brass wall sconces, tall oak lectern with open illustrated herbal, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 14%",
        "add": "pressed silver leaves and painted golden chamomile blossoms across clean cream parchment page margins",
        "where": "open parchment surface resting flat on top of the oak lectern, never covering the carved stone owl arch or background sconces",
    },
    34: {
        "id": "06.2",
        "from": "06",
        "keep": "carved stone owl arch, tall oak lectern with open herbal, warm brass sconces, limestone stair risers, same oil painting brushwork and candlelight, no text",
        "camera": "pan right 8%",
        "add": "thick woven wool wall tapestry depicting muted moss-green cedar forests and quiet woodland streams",
        "where": "right curved stairwell wall climbing upward past the lectern, never covering the carved owl arch or open herbal book",
    },
    35: {
        "id": "06.3",
        "from": "06",
        "keep": "carved stone owl arch, eastern stair landing, warm brass sconces, tall oak lectern with open herbal, same oil painting brushwork and candlelight, no text",
        "camera": "tilt up 10%",
        "add": "tall upper arched openings framing tiny candle flames gleaming like calm stars across the dark timber gallery below",
        "where": "upper stairwell gallery opening above the landing arch, never covering the carved owls or oak lectern",
    },
    39: {
        "id": "07.1",
        "from": "07",
        "keep": "high wooden cedar balcony, hovering silk-tied parchment scrolls, carved oak shelves, warm candlelight, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 12%",
        "add": "slender handmade cream scroll tied with a pale gold silk ribbon floating calmly near the balcony railing",
        "where": "foreground open air right above the carved oak rail corner, never covering the upper shelves or distant hovering scrolls",
    },
    41: {
        "id": "07.2",
        "from": "07",
        "keep": "high cedar gallery balcony, hovering cream parchment scrolls with silk ribbons, carved oak bookcases, warm candlelight, same oil painting brushwork and candlelight, no text",
        "camera": "tilt down 8%",
        "add": "smooth oak lectern holding an unrolled parchment sheet with neat circular ink moon and tide diagrams",
        "where": "lower foreground balcony corner beside the wooden balustrade, never covering the upper floating scrolls or tall shelves",
    },
    47: {
        "id": "07.3",
        "from": "07",
        "keep": "high cedar balcony, carved oak bookshelves, silk-tied hovering scrolls, warm brass candlelight, same oil painting brushwork and candlelight, no text",
        "camera": "pan left 8%",
        "add": "antique engraved copper reading globe nestled inside a carved walnut cradle beside a tall leaded corner window",
        "where": "far left recessed window alcove behind the oak rail, never covering the central hovering scrolls or main bookcases",
    },
    57: {
        "id": "08.1",
        "from": "08",
        "keep": "low stone hearth fire, deep green velvet armchair with draped cream wool blanket, stoneware teapot on oak desk, starlit arched window, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 8%",
        "add": "Aurelius the grey cat curled neatly asleep beside a low padded footstool on the hearth rug",
        "where": "warm wool hearth rug corner directly beside the green armchair base, never covering the hearth fire, teapot, or arched window",
    },
    60: {
        "id": "08.2",
        "from": "08",
        "keep": "low stone hearth fire, deep green velvet armchair with cream wool blanket, oak desk with stoneware teapot, tall starlit window, same oil painting brushwork and candlelight, no text",
        "camera": "pan right 8%",
        "add": "matching ceramic teacup on a silver tray and small lidded cream honey pot with slender warm chamomile steam",
        "where": "right corner surface of the oak reading desk beside the armchair arm, never covering the stone hearth fire or starlit window",
    },
    65: {
        "id": "08.3",
        "from": "08",
        "keep": "stone hearth embers, deep green velvet armchair with cream wool blanket, stoneware teapot, tall arched starlit window, same oil painting brushwork and candlelight, no text",
        "camera": "tilt down 8%",
        "add": "heavy open leather chronicle resting cleanly beside a brass candlestick on the desk corner with dark brown verse lines",
        "where": "lower right oak desk margin beside the velvet chair arm, never covering the hearth grate, stoneware teapot, or arched window",
    },
    75: {
        "id": "09.1",
        "from": "09",
        "keep": "plush green velvet armchair edge, oak desk with dimming candles inside crystal chimneys, closed stoneware teapot, tiny brass hourglass, leaded window, same oil painting brushwork and candlelight, no text",
        "camera": "pan left 8%",
        "add": "thin ribbon of pale silver mist drifting slowly between distant moonlit pine ridges outside",
        "where": "distant dark mountain valley view beyond the leaded window panes, never covering the crystal candle chimneys or brass hourglass",
    },
    81: {
        "id": "09.2",
        "from": "09",
        "keep": "dimming cream tapers inside clear crystal chimneys, oak desk corner, closed stoneware teapot, tiny brass hourglass, starry leaded window, same oil painting brushwork and candlelight, no text",
        "camera": "zoom in 12%",
        "add": "faint amber candle reflections gleaming silently inside wavy dark leaded window panes",
        "where": "upper leaded glass panes behind the oak desk, never covering the shrinking candle flames, brass hourglass, or teapot",
    },
    88: {
        "id": "09.3",
        "from": "09",
        "keep": "green velvet armchair edge, oak desk with crystal candle stand, stoneware teapot, brass hourglass, tall starlit glass, same oil painting brushwork and candlelight, no text",
        "camera": "zoom out 8%",
        "add": "one tall taper burned peacefully dark beside its brass socket leaving two quiet flames inside clear glass",
        "where": "outer brass candle dish edge on the oak desk, never covering the remaining two flames, tiny hourglass, or window stars",
    },
    94: {
        "id": "10.1",
        "from": "10",
        "keep": "lone candle burning inside crystal glass, closed leather chronicle, glowing hearth ash, dark oak bookshelves under starlight, same oil painting brushwork and low candlelight, no text",
        "camera": "pan left 8%",
        "add": "Aurelius sleeping peacefully on the wool rug beside white hearth ash blanketing deep rose coals",
        "where": "lower left hearthstone rug border below the bookshelves, never covering the lone crystal candle or closed leather chronicle",
    },
    97: {
        "id": "10.2",
        "from": "10",
        "keep": "lone candle inside crystal chimney, closed leather book, soft glowing hearth ash, dark oak shelves, same oil painting brushwork and low candlelight, no text",
        "camera": "zoom in 10%",
        "add": "second darkened candle socket resting cleanly beside the remaining single flame on the oak desk",
        "where": "right desk surface beside the lone crystal chimney, never covering the single flame, closed book, or dark hearth ash",
    },
    102: {
        "id": "10.3",
        "from": "10",
        "keep": "lone candle inside crystal glass, closed leather book, glowing hearth ash, shadowed oak shelves, same oil painting brushwork and low candlelight, no text",
        "camera": "tilt down 8%",
        "add": "single cooled golden beeswax drop resting still along the polished brass holder rim",
        "where": "foreground brass candle base beside the closed leather book cover, never covering the lone glass-shielded flame or bookshelves",
    },
    110: {
        "id": "11.1",
        "from": "11",
        "keep": "fading golden flame inside crystal glass, white hearth ash over faint rose embers, shadowed wool rug, velvet armchair edge, same oil painting brushwork and dim dusk, no text",
        "camera": "pan left 6%",
        "add": "Aurelius tucked warmly asleep beside the padded footstool on the dark hearth rug",
        "where": "lower left hearth rug edge below the footstool, never covering the fading crystal candle or deep velvet armchair",
    },
    115: {
        "id": "11.2",
        "from": "11",
        "keep": "fading crystal candle dot, white hearth ash, shadowed wool rug, deep velvet armchair edge, dark oak trim, same oil painting brushwork and midnight dusk, no text",
        "camera": "tilt up 8%",
        "add": "tall leaded arched window pane showing frosty winter meadows and clear stars across purple-black sky",
        "where": "upper arched window glass above the shadowed oak desk, never covering the tiny crystal flame or velvet armchair",
    },
    120: {
        "id": "11.3",
        "from": "11",
        "keep": "fading pearl candle dot inside crystal glass, white hearth ash, shadowed wool rug, green velvet chair silhouette, same oil painting brushwork and midnight dusk, no text",
        "camera": "zoom out 8%",
        "add": "faintest rose glow sinking quietly underneath smooth white ash inside the stone grate",
        "where": "stone hearth grate floor beside the dark rug corner, never covering the pearl desk dot or velvet armchair",
    },
    135: {
        "id": "12.1",
        "from": "12",
        "keep": "tall leaded arched window, snow-frosted pine mountains, clear winter constellations under silver starlight, extinguished crystal chimneys on dark walnut desk, same oil painting brushwork and night light, no text",
        "camera": "tilt down 8%",
        "add": "silver starlight resting silently on the closed ceramic honey pot and empty stoneware teacup on the desk",
        "where": "lower right dark walnut desk edge below the window sill, never covering the snow-frosted mountains or starry sky",
    },
    142: {
        "id": "12.2",
        "from": "12",
        "keep": "tall leaded arched window, snow-frosted pine ridges, clear silver constellations, extinguished crystal chimneys on dark walnut desk, same oil painting brushwork and midnight starlight, no text",
        "camera": "pan right 6%",
        "add": "clear pale eastern star clusters gliding above the highest frosted mountain ridge",
        "where": "upper right cloudless starry sky beyond the leaded glass, never covering the dark walnut desk or extinguished crystal chimneys",
    },
    156: {
        "id": "12.3",
        "from": "12",
        "keep": "tall leaded arched tower window, frosted pine ridges, clear midnight constellations, darkened walnut desk with extinguished crystal chimneys, same oil painting brushwork and midnight calm, no text",
        "camera": "zoom out 8%",
        "add": "none",
        "where": "none",
    },
}


def image_lines_for_scene(sid: int) -> list[str]:
    lines: list[str] = []
    if sid in WHOLE_PROMPTS:
        num, desc = WHOLE_PROMPTS[sid]
        lines.append(f"[IMAGE|{num}] {desc}")
    if sid in SUBIMAGES:
        sub = SUBIMAGES[sid]
        lines.append(f"[IMAGE|{sub['id']}] From {sub['from']}")
        lines.append(f"KEEP: {sub['keep']}")
        lines.append(f"CAMERA: {sub['camera']}")
        lines.append(f"ADD: {sub['add']}")
        lines.append(f"WHERE: {sub['where']}")
    return lines


def build_script_lines() -> list[str]:
    out: list[str] = [
        "# EPISODE: EP02_arcane_library_candles",
        "# TARGET_LANG: es",
        "# NATIVE_LANG: en",
        "# BRIEF: Бесконечная башня-библиотека магов ночью, шелест парящих свитков и мягкий свет свечей. Спокойный путь с первого дворика через винтовые лестницы, читальные залы и галереи к верхнему очагу с книгами, чаем и серым котом Аврелием. Звук: Шелест бумаги и тихое пламя свечей. Слова: книга, свеча, башня, читать, огонь, тень, покой.",
        "# Оценка хронометража: акты ~95–110 мин, всего речь ~330–360 мин. Остаток до 600 мин — тихий фон на сборке.",
        "",
    ]

    # Pass 1: ACT_1..ACT_9
    for act_idx, act_name in enumerate(ACT_NAMES):
        out.append(f"## BLOCK: {act_name}")
        if act_idx == 0:
            out.extend([
                "[000|NARRATOR_NATIVE_en|0.88] Let the busy weight of the day settle quietly off your shoulders while your hands rest open and warm. Nothing outside your door needs an answer tonight, and every hurried thought can wait until morning.",
                "[PAUSE|1.5]",
                "[000|NARRATOR_NATIVE_en_scene|0.88] Tonight you step into an endless stone arcane library tower glowing softly with beeswax candles, drifting parchment scrolls, and quiet enchanted warmth under clear autumn stars. Along peaceful oak galleries, Aurelius the grey cat and a silent night archivist keep gentle company while soft parchment rustles overhead.",
                "[PAUSE|1.5]",
                "[000|NARRATOR_NATIVE_en_lantern|0.88] Most of this quiet night unfolds in English, with calm Spanish phrases drifting through now and then and followed softly by their meaning. There is nothing to study or memorize tonight, so simply stay inside the warm candlelight and rest.",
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
    # Map whole image number -> list of subimages
    subs_by_whole: dict[str, list[dict]] = {}
    for sid in sorted(SUBIMAGES):
        sub = SUBIMAGES[sid]
        subs_by_whole.setdefault(sub["from"], []).append(sub)

    for sid in sorted(WHOLE_PROMPTS):
        num, desc = WHOLE_PROMPTS[sid]
        lines.append(f"PROMPT: {desc}, 16:9, no text")
        for sub in subs_by_whole.get(num, []):
            lines.append(f"SUBIMAGE {sub['id']}: From {sub['from']}")
            lines.append(f"KEEP: {sub['keep']}")
            lines.append(f"CAMERA: {sub['camera']}")
            lines.append(f"ADD: {sub['add']}")
            lines.append(f"WHERE: {sub['where']}")
    lines.append("")
    return lines


def qa_validate(script_lines: list[str]) -> list[str]:
    errors: list[str] = []

    def sents(txt: str) -> list[str]:
        return [s.strip() for s in re.split(r"[.!?]+", txt) if s.strip()]

    def words(txt: str) -> list[str]:
        return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ'-]+", txt)

    # 1. Check counts & ID monotonicity in script
    speech_pat = re.compile(r"^\[(\d{3})\|([^|]+)\|([^\]]+)\]\s*(.+)$")
    ids_seen: list[int] = []
    block_counts: dict[str, int] = {}
    current_block = None
    act_target_counts: dict[str, int] = {}
    brief_words_found = {
        "libro": False,
        "vela": False,
        "torre": False,
        "leer": False,
        "fuego": False,
        "sombra": False,
        "paz": False,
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
        speed = m.group(3)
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
            if re.search(r"\bvelas?\b", low):
                brief_words_found["vela"] = True
            if re.search(r"\btorres?\b", low):
                brief_words_found["torre"] = True
            if re.search(r"\blees\b|\bleer\b|\blee\b", low):
                brief_words_found["leer"] = True
            if re.search(r"\bfuegos?\b", low):
                brief_words_found["fuego"] = True
            if re.search(r"\bsombras?\b", low):
                brief_words_found["sombra"] = True
            if re.search(r"\bpaz\b", low):
                brief_words_found["paz"] = True

        # Check colon/semicolon inside TTS speech
        if ":" in text or ";" in text:
            errors.append(f"TTS punctuation ':' or ';' at {sid:03d} {slot}")
        if "suddenly" in text.lower():
            errors.append(f"Forbidden word 'suddenly' at {sid:03d} {slot}")

    # Non-decreasing IDs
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

    # 2. Check all 162 scene tuples deeply
    tu_pat = re.compile(r"\btú\b", re.IGNORECASE)
    bad_grammar_pat = re.compile(
        r"\b(fuera de|toda el agua|como si|para que|antes de que|sin que)\b",
        re.IGNORECASE,
    )
    for sid, act_en, tgt_es, tr_en, rec_en, rec_es, plot_es in ALL_SCENES:
        ae_s = sents(act_en)
        ae_w = len(words(act_en))
        if not (55 <= ae_w <= 70) or not (4 <= len(ae_s) <= 5):
            errors.append(f"ACT_EN {sid:03d}: w={ae_w}, s={len(ae_s)}")
        # Duplicate tail check
        if len(ae_s) >= 2:
            w1 = set(words(ae_s[-2].lower())) - {"the", "a", "an", "and", "of", "in", "to", "your", "with"}
            w2 = set(words(ae_s[-1].lower())) - {"the", "a", "an", "and", "of", "in", "to", "your", "with"}
            if w1 and w2 and len(w1 & w2) / min(len(w1), len(w2)) >= 0.7:
                errors.append(f"ACT_EN {sid:03d} duplicate tail overlap: {ae_s[-2]} // {ae_s[-1]}")

        re_s = sents(rec_en)
        re_w = len(words(rec_en))
        if not (25 <= re_w <= 35) or not (2 <= len(re_s) <= 3):
            errors.append(f"REC_EN {sid:03d}: w={re_w}, s={len(re_s)}")

        rs_s = sents(rec_es)
        rs_w = len(words(rec_es))
        if not (25 <= rs_w <= 40) or not (4 <= len(rs_s) <= 5):
            errors.append(f"REC_ES {sid:03d}: w={rs_w}, s={len(rs_s)}")

        if len(tu_pat.findall(rec_es)) > 1:
            errors.append(f"REC_ES {sid:03d}: too many 'tú' ({len(tu_pat.findall(rec_es))})")
        if len(tu_pat.findall(plot_es)) > 1:
            errors.append(f"PLOT_ES {sid:03d}: too many 'tú' ({len(tu_pat.findall(plot_es))})")

        for lbl, es_txt in [("tgt", tgt_es or ""), ("rec_es", rec_es), ("plot_es", plot_es)]:
            if bad_grammar_pat.search(es_txt):
                errors.append(f"Grammar/calque hit in {sid:03d} {lbl}: {bad_grammar_pat.search(es_txt).group(0)}")

        if sid <= 54 and sid % 3 == 2:
            if not tgt_es or not (4 <= len(words(tgt_es)) <= 7):
                errors.append(f"ACT_1-3 target {sid:03d} invalid length: {tgt_es}")
        elif sid <= 54 and tgt_es is not None:
            errors.append(f"ACT_1-3 target {sid:03d} unexpected")

    # 3. Check all 12 WHOLE and 36 SUBIMAGE appear 3 times in script (ACT, RECALL, PLOT_TARGET)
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
        print("QA ERRORS FOUND:")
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
