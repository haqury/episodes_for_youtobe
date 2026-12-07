#!/usr/bin/env python3
"""Rebuild S03/EP01_maya_jungle_rain/script.md and visual_prompts.md under current rules."""
import re
from pathlib import Path

EP_DIR = Path("channels/LumaDreamLearnSpanish/playlists/S03_ancient_americas_mayaaztec_mysteries/episodes/EP01_maya_jungle_rain")

WHOLE_PROMPTS = [
    (1, "First-person night view of a pale Maya limestone jungle causeway in warm rain under broad wet leaves, a small pool of dim lantern light on wet stone and a distant amber brazier glow through trees, no people"),
    (2, "First-person night view beside a towering wet ceiba tree with sweeping roots and a small weathered limestone frog marker on a mossy stair edge in dim lantern light, no people"),
    (3, "First-person night view from a low carved Maya limestone bridge looking onto black calm river water with small rain rings and mossy stone steps beyond, no people"),
    (4, "First-person night view across a wet cacao garden terrace toward a stepped flat limestone Maya observatory on the ridge with one warm amber doorway, no people"),
    (5, "First-person night view up a wet mortarless limestone observatory stair climbing through mist toward a warm gold doorway framed by carved stone jambs, no people"),
    (6, "First-person view beneath projecting stone eaves at a dry carved limestone threshold, warm jungle rain behind and smooth pale stucco floor with distant red hearth glow ahead, no people"),
    (7, "First-person view inside a stepped corbel-arched dry Maya limestone vault, smooth pale stucco floor and a low circular stone hearth of glowing red hardwood coals in the center, no people"),
    (8, "First-person view of a low carved limestone bench beside warm red coals and a simple fired-clay bowl of frothy hot cacao on a stone slab, thin steam rising, no people"),
    (9, "First-person view of pale carved star dots and curving celestial path grooves on a dry inner limestone vault wall lit by warm amber hearth firelight, no readable glyphs or text, no people"),
    (10, "First-person view along the dry star-carved limestone wall showing shallow dot clusters and horizon grooves softly shadowed beside the quiet vault arch, no people"),
    (11, "First-person view from the low carved limestone bench, dim glowing coals covered in pale ash in front, warm clay cacao bowl nearby, and night rain visible only in the far doorway, no people"),
    (12, "First-person view of the quiet stone observatory vault deep at night, faint ash-softened red coals, clay cup resting on stone, and the star-cut wall in dim amber shadow, no people"),
]

# Scene placement for WHOLE frames (1-based scene ID in 1..162)
WHOLE_AT_SCENE = {
    1: 1, 6: 2, 12: 3, 19: 4, 25: 5, 31: 6,
    37: 7, 55: 8, 73: 9, 91: 10, 109: 11, 127: 12,
}

# Fractional frames: scene_id -> (id_str, whole_num, keep, camera, add, where)
SUBIMAGES = {
    3: ("01.1", 1,
        "pale raised Maya limestone causeway in warm night rain, broad wet overhead leaves, small amber hand-lantern pool on damp stone, dark jungle trunks, same oil painting brushwork and night rain light, no text",
        "pan left 7%",
        "low limestone shrine platform glowing softly with a copal brazier and one distant silent temple attendant silhouette seen from behind in a white cotton mantle",
        "far left background terrace thirty paces off the raised limestone road, never covering the causeway stones, lantern pool, or overhead palms"),
    4: ("01.2", 1,
        "pale raised Maya limestone causeway, damp carved stone curb, broad wet tropical leaves, small dim amber lantern pool on stone, distant ember glow ahead, same oil painting brushwork and night rain light, no text",
        "zoom in 12%",
        "faint wisp of pale copal smoke rising softly above distant trees",
        "upper left canopy gap far above the background treeline, never covering the limestone road or wet foreground leaves"),
    5: ("01.3", 1,
        "pale Maya limestone causeway, broad wet palm fronds overhead, dim lantern pool on damp limestone slabs, dark tree trunks, distant amber glow, same oil painting brushwork and night rain light, no text",
        "tilt down 8%",
        "round clear raindrops clinging along a wide foreground palm frond tip above the mossy road curb",
        "upper right foreground leaf tip framing the edge, never covering the pale causeway path or distant amber glow"),

    7: ("02.1", 2,
        "towering wet ceiba tree trunk, sweeping buttress roots, small carved limestone frog marker, mossy stair edge, dim amber lantern glow, damp jungle ferns, same oil painting brushwork and night rain light, no text",
        "zoom in 12%", "none", "none"),
    9: ("02.2", 2,
        "towering ceiba roots, carved limestone frog marker, mossy hillside edge, dim amber lantern glow, tropical foliage, same oil painting brushwork and night rain light, no text",
        "pan right 9%",
        "dry-laid pale dressed limestone steps emerging evenly from dark earth beside a shallow side drainage channel",
        "lower right ascending slope beyond the carved frog post, never covering the ceiba trunk, buttress roots, or limestone frog marker"),
    11: ("02.3", 2,
        "ceiba buttress roots, weathered limestone frog marker, wet mossy steps, damp jungle ferns, dim lantern glow, same oil painting brushwork and night rain light, no text",
        "tilt up 8%",
        "thin wisps of pale silver mist drifting low over ankle-high wet limestone risers",
        "mid-ground stair surface just above the frog marker, never covering the carved frog, ceiba trunk, or dark upper boughs"),

    13: ("03.1", 3,
        "low carved Maya limestone bridge slabs, mossy stone parapet rail, black calm jungle river water, small silver rain rings, far mossy stone steps, same oil painting brushwork and night rain light, no text",
        "zoom in 10%", "none", "none"),
    15: ("03.2", 3,
        "carved limestone bridge slabs, low rounded stone rail, black calm river surface with small rain rings, glowing emerald moss along far curb, same oil painting brushwork and night rain light, no text",
        "pan left 7%",
        "thin silver river mist gliding softly just above the dark water downstream",
        "left river surface past the stone parapet, never covering the bridge slabs, carved rail, or mossy far steps"),
    16: ("03.3", 3,
        "low carved limestone bridge, black river water with rain rings, mossy far bank steps, dark jungle palms across the shore, same oil painting brushwork and night rain light, no text",
        "tilt up 10%",
        "distant flat limestone ridge outline and one tiny steady amber observatory doorway glow above far treetops",
        "upper center sky horizon far beyond the jungle canopy, never covering the bridge slabs, carved rail, or dark river surface"),

    21: ("04.1", 4,
        "flat limestone terrace path, broad wet wild cacao leaves, low mossy stone curbs, stepped flat Maya observatory on the ridge, single warm amber doorway, same oil painting brushwork and night rain light, no text",
        "pan right 6%",
        "hooded ceramic lantern glow and one calm watchman silhouette seen from behind seated beside a stone incense burner",
        "lower right retaining wall edge beside the far terrace stairs, never covering the limestone walk, cacao leaves, or upper amber doorway"),
    22: ("04.2", 4,
        "wet limestone garden terrace, broad wild cacao leaves with rain droplets, low mossy curbs, distant stepped limestone observatory, warm amber doorway, same oil painting brushwork and night rain light, no text",
        "zoom in 10%",
        "one shallow carved stone rain basin brimming quietly with water ripples",
        "lower left stone curb corner beside the wild cacao fronds, never blocking the terrace walk or distant observatory"),
    24: ("04.3", 4,
        "flat limestone terrace slabs, cacao foliage, distant stepped limestone observatory on ridge, steady warm amber doorway, misty night clouds, same oil painting brushwork and night rain light, no text",
        "tilt up 7%", "none", "none"),

    27: ("05.1", 5,
        "wet mortarless limestone observatory stairs, worn glistening stair centers, warm gold stone doorway above, carved stone jambs, dark ridge mist, same oil painting brushwork and night rain light, no text",
        "zoom in 12%", "none", "none"),
    28: ("05.2", 5,
        "wet cut limestone stairs, carved side masonry wall, rising night mist, warm amber doorway glow pouring down upper treads, same oil painting brushwork and night rain light, no text",
        "pan left 7%",
        "faint weathered geometric stone reliefs along the vertical masonry wall beside the steps",
        "left side carved limestone wall surface flanking the stairs, never covering the wet stair treads or upper gold doorway"),
    30: ("05.3", 5,
        "upper wet limestone steps, warm golden doorway glow, thick carved stone jambs, thin ridge mist, same oil painting brushwork and warm amber light, no text",
        "zoom in 20%",
        "small recessed stone wall niche sheltered dry beneath a lintel beside the upper landing",
        "right outer masonry flank just below the doorway jamb, never covering the upper steps or open amber doorway"),

    32: ("06.1", 6,
        "projecting stone eaves, dry carved limestone threshold slab, smooth pale stucco floor ahead, warm distant red hearth glow, carved stone doorjambs, wet night air behind, same oil painting brushwork and ember light, no text",
        "zoom in 10%", "none", "none"),
    34: ("06.2", 6,
        "carved limestone doorjambs, dry threshold slab, smooth pale lime-stucco floor, low circular red hearth glow in center, dim vaulted stone walls, same oil painting brushwork and warm ember light, no text",
        "tilt up 8%",
        "stepped inward limestone blocks forming the steep Classic Maya corbelled ceiling arch overhead",
        "upper ceiling vault above the doorway lintel, never covering the dry threshold, pale floor, or distant red hearth glow"),
    35: ("06.3", 6,
        "massive carved doorjambs, smooth dry stucco floor, warm red hearth coals inside, quiet limestone walls, same oil painting brushwork and rosy ember glow, no text",
        "zoom in 18%",
        "low carved limestone benches resting neatly along both inner walls",
        "far left and far right lower side wall margins inside the vault, never covering the central stucco floor or hearth coals"),

    42: ("07.1", 7,
        "stepped corbel-arched dry Maya limestone vault, smooth pale stucco floor, low circular stone hearth with glowing red hardwood coals, thin pale ash rim, carved side benches, same oil painting brushwork and ember light, no text",
        "zoom in 10%", "none", "none"),
    47: ("07.2", 7,
        "corbel-arched dry limestone vault, smooth stucco floor, circular stone hearth with red hardwood coals, pale ash border, carved limestone bench, same oil painting brushwork and ember light, no text",
        "pan right 8%",
        "small round fired-clay bowl resting quietly on a warm flat hearth-side stone slab",
        "right rim of the circular stone hearth beside the carved bench, never covering the glowing red coals, pale ash, or vaulted ceiling"),
    52: ("07.3", 7,
        "dry corbelled limestone vault, circular stone hearth with red embers, smooth stucco floor, low limestone bench, clay bowl on side stone, same oil painting brushwork and ember light, no text",
        "tilt down 6%", "none", "none"),

    60: ("08.1", 8,
        "low carved limestone bench, glowing red hearth coals, simple fired-clay bowl of hot frothy cacao on warm stone, thin rising steam, dry stucco floor, same oil painting brushwork and ember light, no text",
        "zoom in 12%", "none", "none"),
    65: ("08.2", 8,
        "carved limestone bench, warm red coals with pale ash, fired-clay bowl of hot cacao with rising steam, dry plaster floor, inner limestone wall, same oil painting brushwork and ember light, no text",
        "pan left 8%",
        "narrow unlit stone horizon-sighting slit and faint pale star carvings visible on the shadowed inner wall behind the hearth",
        "upper left background limestone wall beyond the coals, never covering the fired-clay cacao bowl, red embers, or stone bench"),
    70: ("08.3", 8,
        "low limestone bench edge, warm red embers, fired-clay cacao bowl on stone, thin fragrant steam, dry vaulted limestone backdrop, same oil painting brushwork and ember light, no text",
        "zoom out 10%", "none", "none"),

    78: ("09.1", 9,
        "dry pale inner limestone vault wall, carved round star dots, slender curving celestial path grooves, warm amber hearth firelight glow, no readable marks, same oil painting brushwork and firelight, no text",
        "zoom in 10%", "none", "none"),
    83: ("09.2", 9,
        "pale limestone vault wall, carved round star dots, curving celestial path grooves, soft firelight glow across rock grain, no readable marks, same oil painting brushwork and firelight, no text",
        "pan right 9%",
        "neat high carved circle representing a bright celestial star resting above the curving stone path",
        "upper right smooth limestone wall section along the existing path groove, never covering the lower star clusters or ember light"),
    88: ("09.3", 9,
        "pale carved star dots, curving celestial path grooves on dry limestone wall, warm amber hearth shadows, no readable marks, same oil painting brushwork and firelight, no text",
        "zoom out 8%", "none", "none"),

    96: ("10.1", 10,
        "dry star-carved limestone wall, shallow carved dot clusters, curving horizon grooves, stepped corbel vault arch edge, warm amber ember shadows, same oil painting brushwork and firelight, no text",
        "tilt down 6%",
        "upper edge of the low carved limestone bench resting silently along the wall base",
        "bottom foreground edge below the carved star grooves, never covering the dot clusters, horizon lines, or vault arch"),
    101: ("10.2", 10,
        "star-carved limestone wall, shallow dot clusters, horizon grooves, quiet stepped vault arch, soft firelight glow, same oil painting brushwork and dim ember light, no text",
        "pan left 7%", "none", "none"),
    106: ("10.3", 10,
        "dry star-carved limestone wall, shallow dot clusters, horizon grooves, stepped vault arch, soft warm hearth glow, same oil painting brushwork and dim ember light, no text",
        "zoom out 8%",
        "edge of thin pale ash gathering quietly at the bottom margin beside glowing coals",
        "lower right floor corner below the wall shadow, never covering the carved star lines or limestone arch"),

    114: ("11.1", 11,
        "low carved limestone bench foreground, dim ash-softened red hearth coals in front, warm clay cacao bowl on nearby stone, dry stucco floor, far doorway showing soft night rain, same oil painting brushwork and low ember light, no text",
        "zoom in 8%", "none", "none"),
    119: ("11.2", 11,
        "low stone bench foreground, dim red coals beneath pale ash, clay cacao bowl nearby, dry limestone walls, far rainy doorway frame, same oil painting brushwork and low ember light, no text",
        "pan left 6%",
        "faint silver sheen of steady night rain outside the far limestone doorway frame",
        "distant open doorway rectangle in the background only, never touching the indoor stucco floor, hearth coals, or clay bowl"),
    124: ("11.3", 11,
        "low stone bench edge, dim ash-dusted hearth coals, clay cacao bowl nearby, dry floor, distant dark doorway, same oil painting brushwork and dim ember glow, no text",
        "tilt down 5%", "none", "none"),

    136: ("12.1", 12,
        "quiet limestone observatory vault, faint ash-softened red coals in hearth, clay cacao cup resting on bench stone, star-cut limestone wall in dim amber shadow, same oil painting brushwork and deep night ember glow, no text",
        "zoom out 6%", "none", "none"),
    146: ("12.2", 12,
        "quiet stone vault, dim ash-veiled hearth embers, clay cacao cup resting flat on stone, faint star-cut limestone wall in warm shadow, same oil painting brushwork and deep night ember glow, no text",
        "tilt up 5%", "none", "none"),
    155: ("12.3", 12,
        "quiet stone observatory vault, sleeping embers covered in soft white ash, clay cup on stone bench, dim star-cut wall fading into peaceful nocturnal shadow, same oil painting brushwork and deep night dusk, no text",
        "none", "none", "none"),
}

ACT_NAMES = [
    "ACT_1_SACBE_AND_BRIDGE",
    "ACT_2_OBSERVATORY_CLIMB",
    "ACT_3_THRESHOLD_AND_VAULT",
    "ACT_4_HEARTH_AND_CACAO",
    "ACT_5_CARVED_STAR_WALL",
    "ACT_6_CELESTIAL_STONE_MAP",
    "ACT_7_BENCH_AND_EMBERS",
    "ACT_8_DEEP_VAULT_QUIET",
    "ACT_9_DEEP_NIGHT_STILLNESS",
]

# Scenes 1..162: (id, en_act, es_act_or_None, en_tr_or_None, en_recall, es_recall, es_plot)
SCENES = []

def add_scene(sid, en_act, es_act, en_tr, en_rec, es_rec, es_plot):
    SCENES.append((sid, en_act, es_act, en_tr, en_rec, es_rec, es_plot))

# --- ACT 1 (001..018): 3 mini-stages (001-006 sacbe + distant keeper, 007-012 ceiba/frog/stairs, 013-018 bridge + ridge sighting + night watchman)
add_scene(1,
    "You step off the mossy forest edge onto the pale crushed limestone of an ancient Maya white road called a sacbe. Warm night rain meets your shoulders gently beneath wide green branches overhead. Elevated two feet above jungle mud, this raised stone causeway drains water cleanly away. Ahead through mist glows one steady amber light on the distant hillside.",
    None, None,
    "You step onto the raised white limestone road under warm jungle rain. Ahead, an amber light glows softly on the far hillside.",
    "Subes al camino blanco de piedra bajo la lluvia tibia. La calzada alta queda firme sobre la selva oscura. Delante brilla suave una luz lejana. Tus pasos empiezan sin prisa.",
    "Sales del borde con musgo y subes al camino blanco maya de piedra caliza bajo la lluvia tibia de la noche. Levantada sobre el suelo húmedo de la selva, esta calzada firme aparta el agua con calma mientras delante brilla suave una luz lejana en la colina."
)
add_scene(2,
    "Your hand lantern paints a modest amber circle across smooth lime marl worn even by centuries of barefoot travelers. Broad elephant-ear ferns shimmer brightly along both raised stone curbs. No harsh gust or thunder breaks the quiet tropical shower pattering steadily through tall foliage. Walking inside this gentle rain already loosens the weight across your shoulders.",
    "La lluvia es cálida.", "The rain is warm.",
    "Your small lantern lights smooth white marl beside wet ferns along the curb. Warm rain falls calmly without wind or thunder.",
    "Tu linterna ilumina el suelo liso junto a hojas verdes y anchas. La lluvia tibia cae sin viento fuerte ni ruido duro. Cuidados bordes de piedra guían el paso. Tus hombros descansan.",
    "Tu linterna pinta un círculo tibio sobre la piedra lisa gastada por siglos de viajeros descalzos. Hojas anchas brillan a los lados de los bordes altos sin ningún viento duro en el aire. La lluvia tibia cae pareja y suelta poco a poco el peso de tus hombros."
)
add_scene(3,
    "Thirty paces to the left of the white stone road, a low terrace shrine holds a glowing ceramic incense brazier under sheltering palm thatch. Seen calmly from behind in a plain white cotton mantle, a silent temple attendant rests one hand beside the resin bowl without turning round. Sweet pale copal curls peacefully upward into wet leaves.",
    None, None,
    "Thirty paces off the left curb, a silent attendant in white cotton tends a glowing copal brazier under shelter. Sweet incense smoke rises calmly.",
    "A un lado del camino espera un pequeño altar con fuego suave. Una persona tranquila vestida de blanco cuida el humo dulce de copal. No mira atrás ni habla. El aire huele muy bien.",
    "A treinta pasos a la izquierda del camino blanco descansa una terraza baja con un brasero encendido bajo palma seca. De espaldas y en calma, una figura con ropa blanca de algodón cuida el copal sin girar ni decir palabra mientras sube el humo dulce."
)
add_scene(4,
    "Drifting faintly across the raised causeway, toasted copal pine resin softens the clean scent of rain-washed stone and damp cedar bark. Smooth dark river pebbles pressed inside the white limestone marl steady every boot step cleanly. High overhead, overlapping branches slow fast drops into an easy cadence. Your breathing matches that natural forest rhythm.",
    None, None,
    "Soft copal resin blends with clean wet stone and dark cedar bark. Smooth pebbles keep your footing steady beneath slow canopy drops.",
    "El olor dulce del copal se mezcla con la piedra mojada y la madera oscura. Piedras lisas aseguran cada paso firme. Las hojas altas frenan el agua. Tu respiro sigue ese ritmo lento.",
    "El aroma suave del copal cruza la calzada y se une al olor limpio de piedra mojada y cedro oscuro. Piedras lisas dentro de la caliza firme sostienen cada bota mientras las ramas altas frenan la lluvia en gotas lentas al ritmo de tu respiro."
)
add_scene(5,
    "A wide palm frond leans low above the mossy road curb, gathering clear droplets along its shiny green edge until one bright pearl slips down onto pale stone. Night settles softly across the jungle canopy without sudden chill or restlessness. Looking calmly ahead, you notice how solid, level, and dependable the ancient limestone path remains.",
    "La noche es suave.", "The night is gentle.",
    "A wide palm leaf drops clear beads onto the mossy stone curb. Calm tropical night keeps the raised limestone path level and peaceful.",
    "Una hoja ancha de palma suelta gotas claras sobre el borde verde. La noche calma guarda la selva sin frío alguno. El camino blanco sigue recto y parejo. Todo avanza en paz.",
    "Una hoja ancha de palma cuelga sobre el borde con musgo y suelta gotas claras sobre la piedra pálida. La noche cálida cubre las copas altas sin frío ni apuro mientras la calzada antigua se mantiene firme y pareja delante de tus pasos."
)
add_scene(6,
    "Beyond the shrine clearing, the white stone road meets a deeper green hollow where colossal roots rise above damp limestone curbs. Clean water threads quietly through a narrow side gutter carved to keep the center slab clean. Your lantern touches pale grey bark towering far into dark branches. Stepping near, you reach the giant ceiba threshold.",
    None, None,
    "At the edge of the clearing, the white road meets colossal tree roots beside a carved gutter. Pale grey bark rises into darkness.",
    "Más allá del claro, el camino blanco llega junto a raíces enormes. Un canal corto en la piedra lleva el agua a un lado. La corteza gris sube muy alto. Llegas al umbral del árbol.",
    "Después del claro, el camino blanco entra en una hondonada verde donde raíces enormes abrazan la piedra húmeda. Un canal pequeño en el borde aparta el agua limpia mientras tu luz toca la corteza gris que sube hacia las ramas altas."
)
add_scene(7,
    "A towering ceiba tree anchors the hillside corner with sweeping buttress roots like calm, patient arms. Silver threads of rainwater glide quietly down pale furrowed bark and soak smoothly into emerald moss below. Resting one hand briefly inside a dry sheltered hollow beneath a root, you feel rough warm timber. Beside its base waits a stone marker.",
    None, None,
    "A giant ceiba anchors the slope with broad buttress roots shining in warm rain. Dry bark rests warm inside a sheltered hollow.",
    "Una ceiba enorme afirma la loma con raíces anchas y fuertes. Hilos de lluvia bajan por su corteza clara hacia el musgo verde. Tocas madera seca bajo un hueco alto. Junto a la base espera una señal.",
    "Un enorme árbol de ceiba sostiene la ladera con raíces anchas como brazos calmos. Hilos claros de lluvia bajan por la corteza pálida hacia el musgo espeso. Al tocar un hueco seco bajo la raíz sientes madera tibia junto a una señal de piedra."
)
add_scene(8,
    "Low beside the giant roots sits a weathered limestone post carved with a small sitting frog pointing calmly up the slope. Classic Maya carvers shaped blocks like this using dense flint and obsidian chisels without iron blades or metal hammers. Centuries of warm monsoon showers have rounded every stone edge smoothly. Following that quiet sign, you step upward.",
    "El árbol es grande.", "The tree is large.",
    "Beside the roots sits a limestone post carved with a small frog using flint chisels without iron. Rain has rounded its edges smoothly.",
    "Junto a las raíces espera un poste blanco con una rana tallada sin hierro. Siglos de lluvia tibia suavizan sus bordes antiguos. Miras esa señal pequeña y firme. Subes calmo por el giro verde.",
    "Al pie de las raíces descansa un poste de piedra caliza con una rana pequeña tallada con cinceles de pedernal sin usar hierro. Siglos de lluvia suavizan cada línea mientras sigues con calma esa señal hacia la cuesta."
)
add_scene(9,
    "Just behind the frog marker, pale dressed limestone blocks step cleanly up through rich ferns like natural stone terraces. Builders laid these heavy rectangular slabs dry without mortar, relying solely on flat weight and careful stone chiseling. Warm rainwater glistens across their worn centers while green moss trims each outer seam. Climbing slowly feels solid and effortless.",
    None, None,
    "Behind the marker, heavy dry-laid limestone steps climb through dark ferns without mortar. Rain glistens gently down each worn center tread.",
    "Detrás de la marca suben escalones anchos de piedra caliza sin mezcla ni cal. Cada bloque pesa firme sobre el otro entre helechos verdes. El agua brilla en el centro gastado. Subes fácil y sin esfuerzo.",
    "Detrás de la rana tallada suben bloques anchos de caliza colocados sin mortero, sujetos solo por su propio peso entre helechos verdes. La lluvia brilla suave en el centro gastado mientras el musgo cubre los bordes exteriores."
)
add_scene(10,
    "Each wide stair tread holds plenty of room for both feet to settle evenly without hurrying or sliding. Along the right stone curb, a shallow carved trough guides rainwater swiftly away from the walking path. Cool mineral freshness rises cleanly off wet rock beneath your lantern ring. High canopy leaves keep every heavy drop gentle above your collar.",
    None, None,
    "Broad stone steps give steady footing while a carved side trough drains rain away from the middle. Clean wet stone air rises calmly.",
    "Cada escalón ancho da buen espacio para tus botas firmes. Un canal tallado a la derecha aparta el agua fuera del centro. Sube un olor limpio a roca húmeda. Las hojas altas protegen tu cuello.",
    "Cada escalón ancho ofrece espacio seguro para ambos pies mientras un canal corto a la derecha aparta la lluvia lejos del paso. Aire limpio de piedra húmeda sube calmo mientras las hojas altas suavizan cada gota."
)
add_scene(11,
    "Halfway up the forested shoulder, thin silver mist drifts ankle-high across two shadowed limestone steps without chilling your ankles. Beyond a gentle bend, clean white rain drops tap smoothly against hollow stone basins beside the trail. Listening closely, you hear a new steady murmur rising just ahead through dark palms. Soon moving river water replaces forest hush.",
    "El agua cae despacio.", "The water falls slowly.",
    "Pale ankle-high mist drifts across shadowed stone steps above quiet rain basins. Through dark palms ahead rises a steady low river murmur.",
    "Una niebla baja y suave cruza los escalones oscuros en silencio. Gotas claras caen en huecos de piedra junto a la senda. Más adelante suena un murmullo parejo de río. Las ramas se abren despacio.",
    "Niebla baja y tibia flota a la altura de tus tobillos sobre los escalones oscuros antes de una curva suave. Más allá de las palmas empieza a oírse el murmullo parejo de un río cercano bajo la lluvia."
)
add_scene(12,
    "The limestone stairway rounds a mossy shoulder and opens neatly onto the grassy edge of a calm jungle river. Black water slides unhurriedly between pale mossy banks while falling raindrops trace small silver rings that vanish cleanly downstream. Spanning the dark current ahead sits a low carved limestone bridge. Quiet emerald moss cushions its nearer stone arch.",
    None, None,
    "The steps open onto a calm black river marked by fading rain rings. Across the water stretches a low carved limestone bridge.",
    "La escalera sale frente a un río negro y calmo entre piedras con musgo. Las gotas de lluvia dibujan anillos claros que desaparecen pronto. Un puente bajo de piedra cruza el agua. Todo parece muy sereno.",
    "Los escalones doblan una loma con musgo y salen frente a un río negro y manso bajo la lluvia. Pequeños anillos de plata nacen y se borran en la corriente mientras un puente bajo de piedra caliza cruza hacia la otra orilla."
)
add_scene(13,
    "Stepping gently down to the flat shore landing, you place one boot onto the heavy limestone slab forming the bridge entrance. Unlike swaying timber planks, thick interlocking stones remain completely motionless beneath your full weight. Pale amber light from your lantern illuminates the broad, rain-darkened center line. Crossing over black river water feels grounded and deeply steady.",
    None, None,
    "At the shore landing, broad bridge slabs hold firm and still beneath your weight. Warm lantern light guides your boots along the center.",
    "En la orilla bajas hasta las losas pesadas del puente antiguo. La piedra gruesa queda inmóvil bajo tu peso sin ruido alguno. Tu luz ilumina el centro oscuro y liso. Cruzar el agua da mucha calma.",
    "En la orilla apoyas una bota sobre la primera losa pesada del puente antiguo sin que ceda ni tiemble bajo tu peso. Tu linterna ilumina la línea lisa del centro mientras cruzas con calma sobre el agua oscura."
)
add_scene(14,
    "Along the left side runs a low carved limestone parapet rail, worn smooth by centuries of night walkers and seasonal rains. Your open palm glides effortlessly along its cool rounded top without finding one sharp edge or loose seam. Rain gathers briefly in faint carved grooves before slipping quietly downward into dark current. Calm balance fills both legs.",
    "La piedra es firme.", "The stone is firm.",
    "Your hand glides along the smooth carved parapet worn round by centuries of rain. Solid limestone holds steady above the quiet current.",
    "Tu mano roza un borde bajo de piedra gastado por el tiempo y la lluvia. La roca lisa no tiene puntas duras ni cortes rotos. El agua resbala al río oscuro. Sientes equilibrio firme en las piernas.",
    "Por el borde izquierdo corre un pretil bajo de piedra caliza redondeado por siglos de lluvia. Tu palma pasa por la superficie lisa sin hallar grietas sueltas mientras el agua resbala hacia la corriente tranquila."
)
add_scene(15,
    "Near the center span, cool river air lifts softly off black water and touches your cheeks for one brief refreshing breath. Beneath the low arch, silver mist trails silently downstream while tiny tree frogs chime softly from distant reeds. No boat disturbs the smooth mirror surface below. Far across the opposite shore rise terraced hillside steps.",
    None, None,
    "Over mid-river, mild cool air rises past silver mist while distant frogs chime downstream. Ahead, terraced hillside steps wait beyond the bank.",
    "Sobre el centro del río sube aire fresco entre niebla suave de plata. Lejos suenan ranas pequeñas entre cañas oscuras de la orilla. Ningún bote rompe el agua quieta. Delante esperan gradas anchas de piedra.",
    "Cerca del centro del puente sube aire fresco del río negro y toca un momento tus mejillas. Niebla fina sigue río abajo mientras ranas lejanas cantan entre cañas oscuras antes de llegar a la orilla opuesta."
)
add_scene(16,
    "Raising your eyes above dark river palms ahead, you catch a clean view of the stepped limestone observatory perched high along the distant ridge. Centered inside its flat stone facade glows a single warm amber doorway, steady and sheltered behind thin mist. That quiet light marks the end of tonight's walk. Three calm paces finish the bridge crossing.",
    None, None,
    "Looking up across dark palms, you see the stepped limestone observatory glowing with one warm amber doorway on the ridge above.",
    "Alzas la vista sobre las palmas y ves el observatorio alto de piedra en la cima. En el muro oscuro brilla quieta una sola puerta dorada. Esa luz marca el final del camino. Tres pasos más cruzan el puente.",
    "Al levantar la vista sobre las palmas oscuras ves al fin el observatorio escalonado de piedra sobre la colina. En su muro plano brilla una sola puerta dorada detrás de la niebla anunciando el refugio de esta noche."
)
add_scene(17,
    "Leaving the final limestone slab behind, your boots meet a flat garden terrace paved cleanly in pale stone along the far bank. Broad wild cacao trees border both sides of the level lane, their ribbed pods glistening softly in mild tropical rain. Turning gently along the terraced curb, you feel steady ground welcoming you toward the ridge.",
    "El camino es tranquilo.", "The path is quiet.",
    "Beyond the bridge, your boots step onto a flat stone garden terrace bordered by broad wild cacao trees glistening in warm rain.",
    "Al salir del puente pisas una terraza plana de piedra clara. Árboles de cacao silvestre crecen a los dos lados del paso. Sus hojas grandes brillan bajo la lluvia. Todo el sendero queda muy calmo.",
    "Al dejar atrás la última losa del puente pisas una terraza plana de piedra clara bordeada por árboles silvestres de cacao bajo la lluvia. Sus hojas anchas y frutos brillan suaves al empezar el tramo hacia la loma."
)
add_scene(18,
    "Beside a low retaining wall at the terrace bend sits a hooded ceramic watch lamp beside a silent guardian seen calmly from behind. Resting quietly on a stone bench under narrow stone eaves, the night keeper watches dark trees without turning or breaking the peaceful hush. Passing silently along the lower path, you share calm, unhurried shelter.",
    None, None,
    "Beside a retaining wall sits a calm night watchman seen from behind beside a hooded ceramic lamp under stone eaves, keeping silent watch.",
    "Junto a un muro bajo descansa un vigilante calmo visto de espaldas junto a una lámpara de barro. Guarda la noche en silencio bajo un techo corto de piedra. Pasas sin ruido ni prisa. La paz sigue intacta.",
    "Junto a un muro bajo en la curva de la terraza descansa de espaldas un vigilante tranquilo al lado de una lámpara de barro bajo un alero corto. Cuida la noche en silencio completo mientras pasas calmo hacia la subida."
)

# --- ACT 2 (019..036): Observatory climb, cacao terrace micro-facts, stair drainage, dry eaves, stone threshold
add_scene(19,
    "Walking steadily along the garden terrace, you breathe the rich green scent of wet cacao leaves and crushed limestone earth. Wild cacao flourished naturally inside humid limestone sinkholes scattered across Maya lowlands, shaded carefully beneath taller canopy timber. Smooth carved stone curbs guide your steps effortlessly toward the foot of the hillside stairway ahead.",
    None, None,
    "Along the wet garden terrace, wild cacao trees thrive beside smooth limestone curbs guiding your steps toward the hillside stair.",
    "Por la terraza húmeda crecen árboles de cacao bajo la sombra alta del bosque. Los antiguos mayas cuidaban este fruto precioso en tierras húmedas de piedra. Bordes lisos guían tus botas. Ya ves la escalera arriba.",
    "Avanzas por la terraza húmeda respirando el aroma verde de hojas de cacao y caliza mojada. Los antiguos mayas cultivaban el cacao en hondonadas húmedas bajo árboles altos mientras los bordes de piedra guían tu paso al pie de la escalera."
)
add_scene(20,
    "Beside the first stone terrace bend, a weathered limestone water channel carries overflow neatly from a shallow carved rain basin toward dark fern roots. Even during warm tropical downpours, the broad stone courtyard stays clear of deep mud or slick puddles. Your hand lantern reveals dry edges along every clean slab. Nothing on this ancient hillside path feels hurried.",
    "Hay una casa arriba.", "There is a house up high.",
    "A carved stone channel drains clear rainwater from a terrace basin into dark ferns, keeping the limestone path completely free of mud.",
    "Un canal tallado lleva el agua limpia de una pila de piedra hacia helechos oscuros. Así la terraza de caliza queda libre de barro pesado. Tu luz muestra losas limpias y firmes. Subes con total tranquilidad.",
    "Junto al primer giro, un canal de piedra lleva el agua sobrante de una pila tallada hacia los helechos oscuros. Gracias a ese diseño, la terraza queda limpia sin lodo bajo tu linterna mientras la casa alta espera arriba."
)
add_scene(21,
    "Halfway across the sheltered courtyard, mild mist lifts off dark ferns while one distant torch on the upper ridge casts soft gold across wet rock. Maya astronomers built stone observatories well above rainforest treetops so humid valley haze could never block clear sightlines toward Venus and horizon sunrise points. Looking upward, the warm doorway stays bright and patient.",
    None, None,
    "Maya builders raised observatories above treetops so valley haze would not hide Venus or solstice horizons. Above, the amber doorway waits.",
    "La niebla suave sube de los helechos mientras la casa alta domina la selva. Los antiguos sabios construían arriba para ver el horizonte claro y seguir a Venus sin niebla baja. La puerta dorada brilla firme arriba.",
    "A mitad del patio sube niebla suave de los helechos mientras los constructores mayas levantaron el observatorio sobre las copas para observar el horizonte de Venus y los solsticios sin bruma del valle. Arriba espera firme la puerta dorada."
)
add_scene(22,
    "Pausing calmly beside the shallow stone rain basin, you watch falling drops draw slow silver rings across dark mirrored water. Tiny fragments of pale cedar bark rest along one smooth rim beside lush emerald moss. Breathing deeply, you let the cool freshness settle cleanly into your chest. Ahead across flat flagstones, the lower observatory steps begin rising.",
    None, None,
    "By the shallow stone basin, falling raindrops draw slow silver rings across dark water while flat flagstones lead to the lower stairs.",
    "Junto a la pila baja de piedra, las gotas dibujan anillos lentos de plata sobre el agua oscura. Trozos finos de corteza descansan en el borde con musgo. Respiras aire limpio y calmo. Delante empiezan los escalones.",
    "Al detenerte junto a la pila baja de piedra ves cómo la lluvia dibuja anillos lentos de plata sobre el agua oscura. Respiras aire fresco y limpio mientras las losas planas llegan al pie de la escalera superior."
)
add_scene(23,
    "Standing before the wide base of the hillside staircase, you tilt your chin gently up toward that steady golden rectangle on the cliffside. Rain turns finer here above the sheltered palms, brushing lightly across your hair without chilling your cheeks. Broad cut limestone treads invite your boots upward one easy rise at a time. Each step looks solid and wide.",
    "Miras la luz arriba.", "You look at the light above.",
    "At the stair base, fine rain brushes your hair softly while broad cut limestone steps climb steadily toward the glowing golden doorway.",
    "Al pie de la subida miras hacia el rectángulo dorado en lo alto. La lluvia llega aquí más fina y tibia sobre tu frente. Escalones anchos de caliza invitan a subir despacio. Cada paso se siente muy firme.",
    "De pie al pie de la gran escalera alzas la vista hacia el marco dorado en lo alto. Aquí sobre las palmas la lluvia cae más fina y tibia mientras los peldaños anchos de piedra caliza te invitan a subir sin apuro."
)
add_scene(24,
    "Warm forest air rises gently up the valley slope behind your shoulders, carrying sweet wet earth and faint lingering copal from below. Your hand lantern burns calm and small beside your hip, unneeded now where higher light spills downward. Stepping forward across the final level flagstone, you lift your boot onto the first broad riser.",
    None, None,
    "Warm valley air carries sweet earth and faint copal up behind you as you cross the final flagstone onto the first wide stair.",
    "Aire tibio del valle sube detrás con olor dulce a tierra húmeda y copal lejano. Tu linterna pequeña cuelga tranquila junto a tu mano. Cruzas la última losa plana. Pisas al fin el primer escalón ancho.",
    "Aire tibio del valle sube tras tus hombros con aroma a tierra húmeda y copal lejano. Con tu linterna tranquila junto a la cadera cruzas la última losa plana del jardín y apoyas el pie en el primer escalón ancho."
)
add_scene(25,
    "Broad limestone steps ascend smoothly up the steep ridge face, fitted tightly stone against stone without mortar or iron pins. Maya masons cut subtle outward tilts and side grooves into stair risers so tropical showers flowed smoothly clear of walkers' heels. Thin sheets of clear water gleam softly across each worn stone center under faint golden light.",
    None, None,
    "Mortarless limestone steps climb the ridge smoothly with subtle rainwater grooves keeping the broad centers steady beneath your soles.",
    "Escalones anchos de piedra caliza suben por la colina sin mortero ni hierro. Cortes finos apartan el agua de lluvia hacia los bordes. Hilos claros brillan suaves en la piedra gastada. Subes paso a paso con calma.",
    "Los anchos peldaños de caliza suben por la ladera encajados piedra con piedra sin mortero ni hierro, con leve caída y surcos que apartan el agua de tus talones mientras la luz dorada de arriba baja por el centro gastado."
)
add_scene(26,
    "Halfway up the stone flight, even the tallest rainforest trees sink quietly below a low carved limestone parapet along your left shoulder. The wide tropical night opens calmly overhead like dark velvet beneath faint drifting mist. No noisy gale crosses this sheltered ridge. Leaning lightly toward the inner cliff wall, your steps keep an easy, even cadence.",
    "El camino sube despacio.", "The path climbs slowly.",
    "Halfway up, the tall jungle canopy drops below the stone parapet while quiet misty night opens calmly around the sheltered stairway.",
    "A mitad de la escalera las copas altas quedan por debajo del muro bajo. La noche oscura se abre como terciopelo suave con niebla fina. Ningún viento fuerte molesta en la altura. Sigues subiendo tranquilo y firme.",
    "A media subida las copas más altas quedan debajo del pretil bajo de piedra mientras la noche se abre tibia y mansa sobre el valle. Sin ráfagas de viento en esta ladera protegida, tus pasos mantienen un ritmo parejo."
)
add_scene(27,
    "Walking near the massive observatory retaining wall, you notice how the tall stone facade shelters your shoulders from slanting drops. Amber radiance pours further down the stairs now, illuminating three or four damp limestone treads clearly at once. Every carved joint stays completely silent and immovable against mountain weather. Warm woodsmoke and roasted cacao drift faintly from above.",
    None, None,
    "Close beside the tall stone facade, warm amber doorway light spreads down several damp treads while faint woodsmoke and cacao drift downward.",
    "Junto al muro alto de piedra la lluvia cae ya más suave sobre tus hombros. La luz dorada de la entrada baja por varios escalones húmedos. Un olor leve a humo y cacao viene desde arriba. El refugio está cerca.",
    "Al caminar junto al muro alto del observatorio, la pared te protege de la lluvia oblicua mientras la luz ámbar alumbra varios peldaños húmedos a la vez y baja desde la entrada un aroma suave a humo limpio y cacao."
)
add_scene(28,
    "Resting your open fingertips lightly against the vertical limestone blocks, you trace faint weathered geometric borders carved centuries ago with stone chisels. Rain fills narrow grooves briefly before gliding downward toward lower terraces. Cool rock feels remarkably dense, solid, and reassuringly old beneath your knuckles. Just above this landing, dry recessed masonry waits out of the rain.",
    None, None,
    "Your fingers touch weathered geometric carvings on the solid vertical masonry while faint rainwater slips downward toward lower terraces.",
    "Tus dedos tocan bordes antiguos tallados en el muro liso de caliza. El agua llena un instante las líneas finas y baja hacia la terraza. La roca firme se siente vieja y segura. Ya falta poco arriba.",
    "Al apoyar los dedos en los sillares verticales sientes relieves geométricos antiguos gastados por siglos de lluvia. La piedra densa y sólida bajo tus nudillos acompaña tu subida mientras el alero superior aparece cerca."
)
add_scene(29,
    "Clean rainwater sounds quieter now, tapping lightly across upper stone cornices rather than pouring straight down into your eyes. You climb easily without counting steps, letting calves and ankles work smoothly along the gentle incline. Shallow puddles on worn stone centers reflect warm amber gold like calm dark mirrors. Almost all the wet forest trail now rests below.",
    "La pared es grande.", "The wall is large.",
    "Upper cornices soften the rain while shallow step puddles reflect warm amber gold along the calm final climb toward shelter.",
    "Arriba los bordes de piedra frenan el agua sobre tu cabeza. Charcos finos en cada escalón reflejan un brillo dorado de la puerta. Casi todo el bosque oscuro queda atrás abajo. Tu respiro sigue muy sereno.",
    "La lluvia suena más suave al caer sobre las cornisas superiores mientras pequeños espejos de agua en los peldaños reflejan el brillo dorado de la puerta y dejan casi toda la selva abajo."
)
add_scene(30,
    "Beside the top landing, a small arched wall niche carved neatly into thick limestone holds dry pale powder untouched by passing rain. Seeing that dry pocket inside solid rock brings immediate quiet relief after walking miles under wet leaves. Only three broad steps separate your boots from the projecting stone eaves. Sweet roasted cacao warmth greets your face clearly.",
    None, None,
    "Near the top landing sits a small sheltered stone niche kept dry beneath its lintel, three steps below projecting stone eaves.",
    "Junto al descanso alto hay un pequeño hueco seco dentro del muro grueso. El agua de la selva no entra jamás debajo de su borde de piedra. Solo tres escalones te separan del alero. Llega aire tibio de cacao.",
    "Junto al descanso final aparece un pequeño nicho cavado en el muro grueso cuyo interior permanece completamente seco. Tres anchos peldaños te separan del alero protector mientras el aroma cálido de cacao tostado sale a recibirte."
)
add_scene(31,
    "Stepping beneath the wide projecting limestone eaves, you hear falling raindrops stop touching your hair and coat all at once. Ahead sits the broad carved threshold stone, wet only along its outer edge where forest mist kisses rock. Across its matte inner half, pale dry stone glows softly rosy from hearth embers within. Wet night stays behind your heels.",
    None, None,
    "Under projecting eaves, rain stops touching your shoulders at once before a broad threshold stone glowing rosy from embers inside.",
    "Entras bajo el alero ancho de piedra y la lluvia deja de tocar tu ropa. Delante espera una losa grande y seca en su mitad interior. Brilla con una luz tibia de brasas desde adentro. La noche mojada queda atrás.",
    "Al cruzar bajo el ancho alero de caliza cesa de golpe la lluvia sobre tu abrigo y cabello. Delante espera el umbral grueso de piedra, húmedo solo en su borde exterior y seco y rosado por el resplandor de las brasas de adentro."
)
add_scene(32,
    "Standing calmly on the broad threshold slab, you pause for two slow breaths before stepping inside the vaulted observatory chamber. Warm dry air wraps gently around damp sleeves and cools the faint chill across your wrists. Inside the quiet room, low circular stone walls frame a tidy ring of red hardwood coals. No smoke stings your eyes anywhere.",
    "La puerta está cerca.", "The door is near.",
    "On the threshold slab, warm indoor air wraps around damp sleeves while a tidy ring of red coals glows calmly inside without smoke.",
    "Sobre el umbral firme sientes aire tibio y seco en tus mangas mojadas. Adentro espera un círculo bajo de piedras con brasas rojas muy calmas. No hay humo molesto en el cuarto. Todo invita a descansar.",
    "De pie en el umbral ancho respiras dos veces con calma mientras el aire seco y tibio envuelve tus mangas húmedas. Adentro, un círculo bajo de piedra guarda brasas rojas limpias sin humo que lastime los ojos."
)
add_scene(33,
    "Smooth pale lime stucco covers the floor inside the entrance, sealing out ground dampness cleanly across centuries of tropical seasons. Classic Maya builders burned limestone and mixed it with tree-bark sap to create hard, satin-smooth plaster floors that stayed dry during monsoon nights. Stepping gently off wet border rock, your soles meet warm clean plaster without making a sound.",
    None, None,
    "Smooth lime stucco mixed with tree sap seals the indoor floor completely dry beneath your boots as you step past the threshold.",
    "Un suelo liso de estuco blanco cubre el cuarto por dentro y guarda la humedad afuera. Los antiguos mezclaban cal con savia de árbol para lograr piedra seca y suave. Pisas adentro sin hacer ruido. Todo está limpio.",
    "Un suelo liso de estuco blanco sella la cámara por dentro gracias a cal quemada mezclada con savia de árbol usada por los mayas para mantener seca la piedra. Al pasar del borde mojado pisas superficie tibia y limpia sin hacer ruido."
)
add_scene(34,
    "Look upward as you cross the threshold toward the classic Maya corbelled ceiling vault stepping inward layer by layer overhead. Rather than curving a rounded arch with a central keystone, builders balanced overhanging flat limestone courses through thick wall weight alone. Heavy stone slabs seal out the jungle rain completely while turning roof drops into soft muffled taps.",
    None, None,
    "Overhead, flat limestone courses step inward into a steep corbelled Maya vault balanced by thick wall weight, sealing out all rain.",
    "Arriba las piedras planas avanzan paso a paso hasta formar una bóveda maya alta y seca. El peso grueso de los muros sostiene el techo sin viga de madera. La lluvia queda afuera arriba. Suena como tambor suave.",
    "Al mirar hacia arriba contemplas la bóveda maya de saledizo donde hiladas planas de caliza avanzan hacia el centro sostenidas por el peso grueso del muro. Así el techo sella por completo la lluvia y la vuelve un murmullo leve."
)
add_scene(35,
    "Massive carved doorjambs rise smooth and dry on both sides of the entrance, still holding clean stone-chisel ridges untouched by jungle weather. Stepping fully beneath the arched ceiling, you hear falling rain soften instantly from close splatter into quiet distant hush. Along both inner walls, low carved limestone benches offer calm resting seats beside warm red embers.",
    "El suelo está seco.", "The floor is dry.",
    "Dry carved doorjambs frame the entrance while stepping completely indoors softens roof rain into distant hush beside low carved limestone benches.",
    "Los bordes gruesos de la puerta guardan el cuarto seco de toda lluvia. Al entrar del todo el agua suena lejana sobre el techo alto. A los lados esperan bancos bajos de piedra caliza. El aire interior es muy suave.",
    "Las jambas gruesas de piedra seca enmarcan la entrada mientras das un paso completo adentro y el ruido de la lluvia se vuelve un murmullo lejano sobre el techo, dejando a los lados bancos bajos de caliza junto a las brasas."
)
add_scene(36,
    "Lowering your small hand lantern until its tiny wick rests quiet beside your hip, you let warm ember light guide your eyes indoors. Mild hearth warmth spreads evenly across pale plaster blocks from floor to vaulted ceiling without harsh glare. Every damp crease along your collar starts relaxing naturally. Walking slowly toward the hearth takes scarcely four paces.",
    None, None,
    "Lowering your small lantern, you let steady rosy hearth light fill the pale limestone vault while damp sleeves relax in gentle warmth.",
    "Bajas tu linterna pequeña porque la luz tibia de las brasas llena todo el cuarto seco. Un brillo rojo y suave toca las paredes claras sin molestar la vista. Tus mangas húmedas empiezan a secarse despacio. Avanzas cuatro pasos calmos.",
    "Bajas tu linterna pequeña porque el resplandor rosado de las brasas alumbra con suavidad toda la bóveda clara sin deslumbrar. El calor parejo empieza a secar tus mangas húmedas mientras avanzas cuatro pasos calmos hacia el centro."
)

# --- ACT 3 (037..054): Inside the corbel-arched stone vault & circular hearth
add_scene(37,
    "Now you stand peacefully inside the low corbel-arched limestone vault, surrounded on every side by clean dry rock and settled silence. Centered across the smooth pale stucco floor sits a neat circular hearth ringed with carved limestone curbing. Glowing red hardwood coals pulse softly beneath a fine layer of pale white ash. Nothing inside this ancient chamber feels hurried.",
    None, None,
    "Inside the corbelled limestone vault, a circular carved hearth holds red hardwood coals pulsing quietly under fine white ash.",
    "Dentro de la bóveda alta de piedra descansa un hogar redondo en el suelo claro. Brasas rojas de madera dura brillan bajas bajo una capa fina de ceniza blanca. Ningún ruido apura el cuarto. Todo respira calma honda.",
    "Ya estás dentro de la bóveda maya de caliza seca, rodeado por muros limpios y quietud honda. En medio del suelo de estuco descansa un hogar circular de piedra con brasas rojas de madera dura bajo un manto fino de ceniza blanca."
)
add_scene(38,
    "No tall crackling flame rises out of the circular stone hearth, only dense tropical hardwood coals holding hours of calm steady warmth. Maya caretakers chose slow-burning sapodilla and ramón wood so indoor night chambers stayed gently heated without filling vaulted ceilings with heavy smoke. Standing nearby, rosy light softens every weathered corner of the dry limestone walls.",
    "Hay fuego rojo.", "There is red fire.",
    "Dense sapodilla hardwood coals hold steady smokeless warmth inside the stone ring while soft rosy light touches every pale vault wall.",
    "No hay llama alta ni humo molesto sobre el aro de piedra. Solo maderas densas de la selva guardan calor parejo durante toda la noche. Una luz roja y tibia baña las paredes secas. El cuarto se siente seguro.",
    "No saltan llamas altas ni humo espeso del hogar circular, porque las maderas densas de chicozapote y ramón guardan brasas limpias durante horas. Su resplandor rosado suaviza cada rincón seco de la bóveda caliza."
)
add_scene(39,
    "Gentle radiant warmth rises cleanly through your damp leather soles and ankles from the smooth limestone floor warmed around the hearth. Pale plaster holds that lingering heat evenly without growing hot to touch. Back behind your shoulders, the open doorway frames silver threads of tropical rain falling harmlessly outside. Inside dry vault walls, quiet comfort settles deep.",
    None, None,
    "Mild warmth rises through your boots from smooth hearth-warmed plaster while tropical rain stays harmlessly outside the distant open doorway.",
    "Un calor suave sube desde el suelo seco de estuco hasta tus botas húmedas. La piedra guarda bien ese abrigo parejo sin quemar nunca. Detrás queda la puerta abierta con lluvia tibia afuera. Adentro todo descansa en paz.",
    "Un calor suave sube desde el estuco liso hasta tus botas húmedas mientras el suelo guarda el abrigo sin quemar. Atrás, la puerta abierta muestra hilos de lluvia tibia que caen afuera sin entrar jamás."
)
add_scene(40,
    "Stepping slightly closer around the circular stone curb, you hold both open palms out at comfortable waist level toward the rosy embers. Cool dampness along your knuckles lifts smoothly away into dry toasted air within a few calm breaths. Thin wisps of faint steam curl gently off your wool cuffs and vanish overhead. Your fingers loosen cleanly from wrist to tip.",
    None, None,
    "Holding your open hands above the circular curb, mild dry hearth heat warms cool knuckles while thin wisps lift off your cuffs.",
    "Extiendes ambas manos abiertas cerca del aro tibio de piedra sin tocar la ceniza. El aire seco borra rápido el frío húmedo de tus dedos. Hilos breves de vapor suben y se pierden arriba. Tus manos quedan sueltas y tibias.",
    "Al acercarte al aro de piedra extiendes ambas palmas abiertas hacia las brasas rosadas. El frío húmedo se va pronto de tus nudillos y breves hilos de vapor suben de tus puños secos hacia lo alto de la bóveda."
)
add_scene(41,
    "Looking closely along the inner plaster walls, you notice how thick limestone slabs absorb every valley echo instead of ringing hollowly. Even when a tiny ember shifts softly beneath white ash, the gentle sound melts straight into warm stone stillness. Out on the high roof above, falling raindrops keep a faint soothing beat. Inside this chamber, calm focus gathers effortlessly.",
    "El cuarto es seco.", "The room is dry.",
    "Thick limestone walls absorb echoes so each tiny settling coal melts into silence while roof rain taps faintly far above.",
    "Las paredes gruesas de caliza apagan todo eco dentro de la cámara alta. Cuando una brasa baja se acomoda bajo la ceniza blanca, el sonido muere en paz. Arriba suena muy lejos la lluvia en el techo. Adentro reina el silencio.",
    "Los muros gruesos de caliza absorben cualquier eco interior, de modo que hasta el leve crujido de una brasa bajo la ceniza se funde en quietud mientras la lluvia suena lejana sobre el techo."
)
add_scene(42,
    "Pacing slowly halfway round the glowing ring, you study how neatly the circular stone curb sits flush against pale floor plaster. Every curved block matches its neighbor with scarcely a hairline seam anywhere along the base. Dry hardwood ash settles softly inward toward the red center like pale snow. Stepping slowly beside the hearth requires zero effort or thought.",
    None, None,
    "Walking slowly around the hearth, you see smooth curved curb stones fitted tight against pale floor plaster beside soft white ash.",
    "Caminas despacio alrededor del aro limpio y notas cómo encaja cada bloque curvo en el suelo liso. La ceniza blanca cae suave hacia el centro rojo sin salir del borde. No hay prisa en tus pasos. Todo el lugar guarda orden.",
    "Das media vuelta lenta alrededor del hogar y observas cómo las piedras curvas del borde encajan limpias en el estuco blanco mientras la ceniza cae suave hacia el centro rojo."
)
add_scene(43,
    "Along the right edge of the limestone curb rests a small round clay bowl perched safely on a flat warmed stone slab. Rich roasted cacao aroma drifts subtly upward from the dark ceramic vessel without overpowering clean cedar and stone. Warm ember glow paints a bright orange crescent along its smooth clay curve. No attendant stands waiting beside it to hurry you.",
    None, None,
    "On a flat stone slab beside the hearth sits a small round clay bowl releasing warm roasted cacao aroma in rosy ember light.",
    "Sobre una losa plana junto al borde tibio descansa una taza redonda de barro cocido. De su boca oscura sube un olor rico a cacao tostado y suave. El brillo rojo pinta un lado del barro. Nadie espera ni apura allí.",
    "En una losa plana junto al borde derecho del hogar descansa una taza redonda de barro cocido. De ella sube un aroma cálido a cacao tostado bajo la luz rosada de las brasas sin nadie alrededor que apure tu descanso."
)
add_scene(44,
    "Nearby along the sheltered stone wall waits a broad carved limestone bench, low and wide enough to invite unhurried rest. Its smooth upper face has absorbed mild radiant heat from the central embers all evening long. Trailing your fingertips lightly over the cool dusty edge reveals silky finished limestone. Soon you will sit right beside those quiet coals.",
    "La luz es baja.", "The light is low.",
    "Along the nearby wall sits a broad carved limestone bench warmed slightly by the central embers and polished silky smooth.",
    "Junto a la pared espera un banco ancho de piedra caliza tallada. Su parte alta guarda calor suave de las brasas bajas del centro. Pasas los dedos por el borde liso y limpio. Ese asiento invita a descansar largo rato.",
    "Junto a la pared protegida aguarda un banco ancho de caliza cuya superficie lisa conserva el calor suave de las brasas centrales. Al rozar su borde con los dedos sientes la piedra firme dispuesta para tu descanso."
)
add_scene(45,
    "Above the bench along the far inner wall, faint shallow lines cut into dry pale limestone catch warm ember light gently along their bevels. From here beside the coals, those quiet grooves look like delicate constellations linked across stone sky. Unlike outdoor reliefs worn smooth by storms, every fine point inside stays crisp and clean. You plan to read them seated comfortably.",
    None, None,
    "Across the inner wall above the bench, faint shallow star grooves catch amber ember light cleanly along dry protected limestone.",
    "Sobre el banco, en la pared interior, líneas finas talladas en piedra seca toman luz tibia de las brasas. Desde aquí parecen estrellas suaves unidas en un mapa antiguo. La lluvia de afuera jamás borró sus puntos. Pronto podrás mirarlas sentado.",
    "Sobre el banco, en el muro interior, líneas finas talladas en caliza seca recogen el brillo tibio de las brasas como pequeñas estrellas unidas en silencio, intactas bajo el techo seco."
)
add_scene(46,
    "Turning once more toward the distant open entrance before sitting down, you see silver rainforest rain falling calmly past dark stone jambs. Not a single wet gust slips across the dry floor border to chill the room. Warm interior shelter holds steady at mild, comforting stillness. You feel completely safe watching midnight water pass far outside.",
    None, None,
    "Glancing back at the open doorway, silver rain falls peacefully past dry stone jambs without sending any chill inside the vault.",
    "Miras un momento atrás hacia la puerta abierta en la sombra. Hilos de lluvia de plata caen en calma fuera de las piedras secas. Ningún aire frío entra al suelo limpio. Adentro sigues protegido y sereno.",
    "Antes de sentarte echas un vistazo tranquilo hacia la entrada abierta donde hilos plateados de lluvia caen frente a las jambas secas sin dejar entrar ráfagas frías al interior abrigado."
)
add_scene(47,
    "Crossing smoothly back toward the low limestone bench, you notice how light your damp coat feels now that room warmth wraps your ribs. Every trace of valley mist has drifted off your woolen cuffs into calm ceiling air. Both ankles loosen pleasantly after climbing the stone hillside trail. Stepping gently up to the bench feels completely natural.",
    "El hogar da calor.", "The hearth gives warmth.",
    "Walking to the limestone bench, your wool coat feels light and dry while weary ankles loosen gently beside the warm hearth.",
    "Caminas despacio hacia el banco bajo de piedra caliza. Tu abrigo se siente ligero ahora que el aire tibio seca tus mangas. Los tobillos sueltan todo el cansancio del camino alto. Llegas cómodo al borde liso del asiento.",
    "Al acercarte al banco bajo sientes tu abrigo ligero y casi seco mientras el calor del hogar relaja tus tobillos tras la larga subida por la ladera."
)
add_scene(48,
    "You settle smoothly down onto the warm carved limestone bench and let your lower spine rest against dry stone plaster behind. Centered right at knee height glows the quiet circular hearth, radiating even warmth across your shins and hands. Your wet boots rest completely still across dry pale stone. Sitting here asks for zero balance or effort.",
    None, None,
    "You sit on the warm limestone bench with glowing red embers right at knee height and your boots resting still on dry plaster.",
    "Te sientas con calma en el banco tibio de piedra caliza y apoyas la espalda en la pared seca. A la altura de tus rodillas brillan suaves las brasas rojas del centro. Tus botas quedan quietas en el suelo claro. Estar aquí no pide ningún esfuerzo.",
    "Te sientas con calma en el banco tibio de caliza y apoyas la espalda en el muro seco. Frente a tus rodillas laten suaves las brasas rojas mientras tus botas descansan inmóviles sobre el estuco claro."
)
add_scene(49,
    "Leaning comfortably back against dry limestone, you notice how quietly every muscle along your calves begins unwinding from heel to knee. Not a single hurried errand or spoken syllable breaks the stillness of this vaulted sanctuary. Pale ember glow rises and softens lazily across flat wall stones without sharp shadows. Warmth settles deep inside your relaxed chest.",
    None, None,
    "Leaning back against dry stone, tired calves unwind cleanly while soft ember glow moves calmly across quiet vault walls.",
    "Apoyado en la piedra seca sientes cómo se aflojan tus piernas desde el talón hasta la rodilla. Ninguna voz ni encargo rompe el silencio del cuarto abovedado. El brillo suave sube y baja muy lento en el muro. Sientes calma honda en el pecho.",
    "Al recostarte en la pared seca sientes soltarse cada músculo de las pantorrillas mientras el resplandor de las brasas respira lento sobre las piedras del techo."
)
add_scene(50,
    "Directly beside your right knee, thin curls of fragrant steam lift vertically off the clay cacao bowl without bending in any draft. Sweet roasted bean and warm vanilla orchid scents mingle seamlessly with mild wood ash. Lifting neither hand yet, you simply watch pale steam drift upward toward the stepped Maya arch. Everything inside dry walls rests in quiet balance.",
    "El aire está calmo.", "The air is calm.",
    "Right beside your knee, thin steam rises straight from the clay cacao cup untouched by any draft while sweet vanilla scent fills the air.",
    "Justo junto a tu rodilla sube un hilo fino de vapor recto desde la taza de barro. Ninguna corriente mueve ese humo ligero. Olor dulce a cacao y vainilla llena el aire quieto. Todo descansa en equilibrio suave.",
    "Justo al lado de tu rodilla sube un hilo recto de vapor desde la taza de barro sin que lo doble ninguna brisa, mezclando aromas dulces de cacao tostado y vainilla en el aire quieto."
)
add_scene(51,
    "With both forearms resting loosely across your thighs, your breathing deepens naturally to match the quiet, even drop of forest rain outside. Thick limestone ceiling beams turn tropical showers into a continuous velvet murmur high overhead. Each breath enters mild and dry through your nose and leaves without haste. Waiting calmly beside warm coals brings easy contentment.",
    None, None,
    "With forearms resting lightly across your thighs, your slow breathing matches the velvety roof rain above the thick stone beams.",
    "Tus brazos descansan sueltos sobre tus piernas mientras respiras hondo y despacio. Las piedras gruesas del techo vuelven la lluvia en un susurro blando muy arriba. El aire entra tibio y seco sin prisa. Quedarte quieto junto al fuego resulta muy grato.",
    "Con los antebrazos sueltos sobre tus muslos tu respiración se acompasa al murmullo suave de la lluvia sobre las losas gruesas del techo."
)
add_scene(52,
    "Look briefly down at your boots resting neatly beside the pale plaster border of the circular hearth. Warm dry stone radiates comfort gently right into your heels without ever turning hot. Tiny pale ash flakes rest spotless inside the carved stone rim. Sitting still in warm ember glow makes the whole long jungle climb feel pleasantly distant.",
    None, None,
    "Looking down at your still boots beside the carved hearth curb, dry stone warmth softens heels and ankles while ash rests inside the ring.",
    "Miras un instante tus botas quietas junto al aro blanco del hogar. La piedra tibia da abrigo suave a tus talones sin calor duro. Copos finos de ceniza blanca descansan en orden adentro. Toda la subida por la selva queda lejos y tranquila.",
    "Miras tus botas quietas junto al aro limpio del hogar mientras la piedra tibia abriga tus talones y la ceniza fina descansa quieta dentro del círculo."
)
add_scene(53,
    "Reaching calmly sideways toward the flat hearth-side slab, you feel gentle heat radiating steadily off the fired earthen cup before touching its rim. Maya potters shaped simple thin clay bowls to hold frothy warm cacao right beside glowing coals without cracking. Resting both curved palms lightly around the clay feels instantly soothing. You lift the warm cup slowly.",
    "La taza es de barro.", "The cup is of clay.",
    "Reaching toward the hearth stone, you cradle the thin fired clay bowl gently in both palms before lifting its soothing warmth.",
    "Alargas despacio la mano hacia la piedra plana junto a las brasas. Antes de tocarla sientes el calor bueno del cuenco sencillo. Los artesanos hacían barro fino para guardar bebidas tibias sin romperse. Rodeas la taza con ambas palmas.",
    "Extiendes la mano hacia la piedra lateral sintiendo el abrigo del barro cocido hecho para sostener la bebida tibia sin agrietarse, y rodeas la taza con ambas palmas."
)
add_scene(54,
    "Drawing the round clay vessel cleanly toward your chest, you let gentle heat sink steadily from palms into forearms and shoulders. Thin pale steam brushes softly across your chin while rich roasted cacao scent fills every quiet breath. Seated steadily beneath dry limestone arches, you prepare to sip calmly and study the carved night sky ahead.",
    None, None,
    "Drawing the warm clay bowl toward your chest, fragrant steam warms your chin beneath dry limestone arches facing the carved sky wall.",
    "Acercas la taza redonda de barro hacia tu pecho con las dos manos. El calor suave sube por tus brazos hasta los hombros cansados. El vapor tibio toca tu barbilla con olor rico a cacao. Frente a ti espera el muro de estrellas talladas.",
    "Acercas la taza redonda hacia tu pecho dejando que el calor pase de tus palmas a los hombros mientras el vapor dulce roza tu barbilla frente al muro de estrellas talladas."
)

# --- ACT 4 (055..072): Cacao ritual & answering calendar/horizon slit questions (~30-40 min mark)
add_scene(55,
    "Cradling the smooth earthen vessel in both hands, you gaze calmly across thick white froth resting atop dark warm cacao beside the coals. Traditional Maya cacao was beaten into rich airy foam poured smoothly from bowl to bowl without refined sugar, balanced with warm vanilla orchid and toasted maize. Raising the smooth fired rim, you take one slow unhurried sip.",
    None, None,
    "Cradling the earthen bowl of airy unsweetened cacao spiced with vanilla, you lift the smooth clay rim for one slow unhurried sip.",
    "Sostienes la taza de barro con espuma espesa y oscura sobre el cacao tibio. Los antiguos mayas batían esta bebida sin azúcar con vainilla suave y maíz tostado. Alzas el borde liso con calma. Tomas un sorbo lento y bueno.",
    "Sostienes la taza de barro con espuma densa sobre el cacao oscuro preparado al modo maya sin azúcar, perfumado con vainilla y maíz tostado, y tomas un primer sorbo lento."
)
add_scene(56,
    "Warm roasted cacao glides smoothly down your throat, earthy and mildly velvety without any sharp bitterness or hurried heat. Your chest relaxes evenly from collarbone down to ribs with that comforting sip. Outside the distant doorway frame, steady rainforest rain keeps falling softly across wet stones. Inside dry limestone walls, everything tastes warm, sweet, and peacefully slow.",
    "El cacao es dulce y tibio. Descansas muy bien.", "The cacao is sweet and warm. You rest very well.",
    "Velvety roasted cacao warms your chest effortlessly while gentle rainforest rain continues falling softly beyond the distant open doorway.",
    "El cacao tostado baja suave y tibio sin ningún sabor amargo. Tu pecho descansa tranquilo con ese calor agradable adentro. Afuera tras la puerta sigue cayendo lluvia pareja en la selva. Dentro de los muros secos todo es paz.",
    "El cacao tostado baja suave y tibio sin amargor, relajando tu pecho mientras la lluvia sigue cayendo mansa más allá de la puerta lejana."
)
add_scene(57,
    "Resting the warm clay bowl gently against your folded lap, you notice a narrow vertical slit cut cleanly through the thick shadowed wall ahead. Maya astronomer-priests carved narrow stone sighting apertures to catch exact horizon sunrises and Venus beams at dawn and dusk. Even now, dark wet mountain air stays neatly framed outside without letting rain enter the chamber.",
    None, None,
    "Ahead in the shadowed limestone wall sits a narrow vertical sighting slit cut carefully to catch exact horizon sunrises and Venus alignments.",
    "En la pared frente a ti ves una abertura estrecha y recta en la piedra gruesa. Los astrónomos mayas cortaban estas ventanas finas para medir la salida exacta del sol y de Venus. El aire oscuro queda afuera sin dejar pasar lluvia. El muro sigue seco.",
    "En la pared frente a ti notas una rendija vertical estrecha abierta en la caliza gruesa para mirar salidas exactas del sol y de Venus en el horizonte sin dejar entrar la lluvia."
)
add_scene(58,
    "Just beneath that narrow sighting opening, delicate pale dot lines carved into dry inner stone trace celestial positions across the flat plaster wall. Builders carved this indoor star record precisely for cloudy monsoon nights like tonight when storm vapor hides real heavens outside. By matching wall marks against the three-hundred-sixty-five-day solar year and two-hundred-sixty-day sacred calendar, watchers kept time effortlessly.",
    None, None,
    "Below the sighting slit, pale carved star dots preserve 365-day solar and 260-day ritual sky paths inside for cloudy rainy nights.",
    "Debajo de la rendija hay puntos claros tallados en la piedra seca. Guardan adentro el mapa del cielo para las noches cerradas de lluvia como hoy. Miden el año de trescientos sesenta y cinco días y la cuenta sagrada. Así nunca pierden el tiempo.",
    "Justo bajo esa rendija, puntos claros tallados en la pared seca conservan el mapa del año solar de trescientos sesenta y cinco días y la cuenta sagrada de doscientos sesenta para las noches cubiertas de nubes."
)
add_scene(59,
    "Understanding why an ancient sky house needed dry stone star charts inside makes the whole hillside sanctuary feel deeply wise and welcoming. Every element around you—from raised white limestone roads and zero-mortar stairs to corbelled dry vaults and indoor star lines—answers practical rainforest weather with calm craft. Resting your spine smoothly back, you breathe easy inside this shelter.",
    "La casa guarda estrellas y calma.", "The house keeps stars and calm.",
    "Seeing dry star charts built for cloudy rainforest nights ties the raised white causeway, mortarless stairs, and corbelled vault together in calm craft.",
    "Comprendes ahora por qué esta casa guarda un cielo tallado en piedra seca adentro. Todo tiene sentido bajo el clima húmedo de la selva. Calzadas altas, gradas sin mezcla y bóvedas secas trabajan juntas. Tu espalda descansa tranquila contra el muro.",
    "Comprendes así por qué el observatorio guarda un cielo de piedra en su muro seco: desde las calzadas elevadas hasta la bóveda sin mortero y el cacao tibio, todo responde con sabiduría serena al clima húmedo de la selva."
)
add_scene(60,
    "Lifting the clay cup carefully for another unhurried sip, you let fragrant cacao steam drift gently past your cheeks into amber air. Your knuckles feel thoroughly warmed and dry around the smooth earthenware sides. Across the room, glowing red embers cast gentle honey tones along pale carved star dots. Nothing asks you to rise, write, or watch the horizon tonight.",
    None, None,
    "Another slow sip of warm cacao soothes your palms while glowing hearth embers paint honey light across pale carved star marks.",
    "Tomas otro sorbo lento mientras el vapor dulce sube por tus mejillas. Tus dedos están tibios y secos alrededor del barro liso. Al otro lado, las brasas rojas pintan de miel los puntos tallados en la piedra. Nada pide esfuerzo ni prisa ahora.",
    "Das otro sorbo pausado dejando subir el vapor dulce junto a tus mejillas mientras las brasas pintan tonos de miel sobre los puntos claros de la pared."
)
add_scene(61,
    "Setting the earthen bowl calmly back down beside your thigh on the warm bench edge, you let both shoulders drop completely loose. Tightness from walking uphill through wet fern and mist has faded entirely out of your calves. Only comfortable warmth remains inside every muscle from ankle to neck. Soft rain outside weaves a quiet boundary around the stone summit.",
    None, None,
    "Setting the clay cup onto the bench beside you, your shoulders drop loose while hill-climb tiredness melts into steady stone warmth.",
    "Apoyas la taza de barro con cuidado en el borde tibio del banco. Tus hombros caen sueltos por completo ahora. El cansancio del camino alto sale suave de tus piernas. La lluvia lejana envuelve la cima en un círculo de paz.",
    "Dejas la taza tibia sobre el borde del banco y sueltas los hombros por completo mientras el cansancio de la subida desaparece en el calor parejo."
)
add_scene(62,
    "With empty hands resting light and open on your knees, you follow the glowing rim of red coals shrinking faintly beneath fresh white ash. Every soft wood ember keeps radiating steady warmth without noisy sparks or heavy smoke. Pale plaster around the circular curb looks creamy gold in dim hearth light. Breathing feels slower, deeper, and completely effortless now.",
    "Tus manos descansan en paz. El fuego sigue bajo.", "Your hands rest in peace. The fire stays low.",
    "Empty hands rest open on your knees while hardwood coals glow steadily under pale ash without sparks or smoke.",
    "Con las manos libres sobre las rodillas miras brillar las brasas bajo la ceniza blanca. Ninguna chispa salta ni molesta el aire limpio. El suelo claro toma un tono suave de oro junto al aro. Respiras cada vez más lento.",
    "Con las manos abiertas sobre las rodillas observas el aro de brasas bajo la ceniza blanca sin chispas ni humo, respirando más despacio en el aire tibio."
)
add_scene(63,
    "Far beyond the open limestone doorway, night mist wraps quietly around wild cacao fronds and dark ceiba crowns down in the valley. None of that distant wet foliage disturbs your dry resting seat high inside the vault. Here above the canopy, thick mountain stone stands steady through every season. Letting your chin settle slightly, you watch amber light move slowly across rock.",
    None, None,
    "Mist wraps distant jungle trees down below while thick dry mountain stone keeps your bench peaceful and still above the wet canopy.",
    "La niebla abraza los árboles altos allá abajo en el valle oscuro. Nada de esa humedad llega hasta tu asiento seco en lo alto. La piedra gruesa aguanta firme cada estación del año. Miras en paz la luz tibia sobre la roca.",
    "Lejos, la niebla nocturna envuelve los árboles de cacao y las ceibas del valle mientras el muro grueso resguarda tu asiento seco en lo alto de la colina."
)
add_scene(64,
    "Compare the solid dry bench stone beneath your back with the mild evening air glowing gently between your boots and the coals. Smooth finished limestone supports your spine evenly without cold dampness or sharp joints. Warm vanilla cacao lingers pleasantly on your palate like a quiet memory of the forest. Slowly your focus shifts clearly toward the pale wall carvings.",
    None, None,
    "Dry limestone supports your back cleanly while mild hearth warmth rises across your boots and gentle cacao lingers calmly on your palate.",
    "La piedra seca sostiene firme tu espalda sin nada de frío ni humedad. Entre tus botas y las brasas sube un aire tibio muy agradable. Queda el gusto dulce del cacao en tu boca. Tu vista pasa calmo hacia la pared interior.",
    "La piedra seca sostiene tu espalda con firmeza mientras el calor suave sube por tus botas y el gusto dulce del cacao queda en calma al mirar la pared interior."
)
add_scene(65,
    "Along the far interior stone wall, warm orange ember light breathes subtly across shallow carved star marks without harsh glare. Those thin lines look calm and patient, never demanding rapid counting or strict memory. Each smooth little round hollow catches soft amber glow like a tiny sleeping lamp. Watching that steady stone sky eases any remaining daytime thought.",
    "Miras las marcas en la pared. Hay mucha calma.", "You look at the marks on the wall. There is deep calm.",
    "Soft ember light breathes gently over shallow carved star hollows across the far limestone wall, turning each mark into a tiny calm glow.",
    "La luz naranja de las brasas respira suave sobre las marcas de la pared interior. Cada pequeño punto tallado recoge un brillo tierno sin cansar tus ojos. Mirar ese cielo en roca apaga todo pensamiento rápido. Reina una gran quietud.",
    "Por la pared interior la luz tibia respira suave sobre los puntos tallados sin herir la vista, convirtiendo cada pequeño hueco en un brillo calmo que aquieta cualquier pensamiento."
)
add_scene(66,
    "Out across the vaulted ceiling overhead, stepped limestone blocks hold complete silence while steady roof rain taps lightly like distant fingertips on wood. No cold wind slips past the thick carved doorjambs behind your shoulder. Inside this dry circular chamber, red coals, warm clay bowl, and pale stone wall form a complete, peaceful room. Nothing outside calls you away tonight.",
    None, None,
    "Overhead limestone steps hold deep stillness under soft roof rain while warm coals, clay cup, and stone wall form a quiet sanctuary.",
    "Las losas altas del techo guardan silencio entero mientras cae lluvia suave afuera. Ningún viento frío cruza las piedras secas de la puerta. Brasas bajas, taza de barro y pared clara cierran un refugio seguro. Nada te llama afuera esta noche.",
    "Las hiladas altas del techo conservan un silencio hondo bajo el rumor lejano de la lluvia mientras brasas, taza y muro cierran un refugio sereno."
)
add_scene(67,
    "Picking up the warm earthen cup once again with unhurried fingers, you feel gentle heat sinking cleanly into your palms and thumbs. Even half full, the rounded clay vessel still holds cozy warmth stored carefully beside the hardwood coals. One small smooth sip brings roasted cacao comfort back to your tongue. Setting it down softly leaves no clatter on stone.",
    None, None,
    "Cradling the warm clay bowl once more, you take one small smooth sip of cozy cacao and set it silently down on the bench.",
    "Tomas de nuevo la taza tibia de barro entre tus manos calmas. Todavía guarda calor suave junto a las brasas bajas de madera. Das un sorbo corto y dulce de cacao tibio. La dejas otra vez en el banco sin hacer ruido.",
    "Vuelves a tomar la taza tibia entre tus palmas, das otro sorbo corto y dulce de cacao y la apoyas otra vez sin ruido sobre el banco de piedra."
)
add_scene(68,
    "Watching faint orange highlights ripple slowly across dry plaster blocks, you notice how naturally your eyelids begin growing heavy. The rhythmic fall of tropical rain along outer hillside leaves blends calmly into one soft velvet hush. Every mile you walked from white causeway to river bridge now settles pleasantly inside relaxed legs. Only quiet rest waits ahead.",
    "Tus ojos descansan con la luz suave del fuego.", "Your eyes rest with the soft light of the fire.",
    "Soft orange highlights along dry plaster soothe heavy eyelids while distant hillside rain settles into one calm velvet hush.",
    "Reflejos suaves de color naranja pasan despacio por el estuco seco del suelo. Tus párpados empiezan a bajar cómodos con ese brillo bajo. La lluvia en la selva suena como un velo parejo. Todo tu cuerpo busca descanso tranquilo.",
    "Reflejos tibios recorren el suelo liso mientras tus párpados pesan suaves y la lluvia en la selva se funde en un velo parejo de quietud."
)
add_scene(69,
    "Behind your calves, smooth stone holds steady evening warmth that reaches softly upward along your spine without effort. Neither sweat nor damp trail chill touches your neck inside this dry corbelled room. Slow exhalations lengthen effortlessly while shoulders drop lower toward your ribs. Ahead on the pale wall, curved grooves lead gently upward into peaceful vault shadow.",
    None, None,
    "Steady stone warmth holds your spine effortless and dry while long exhales soften your shoulders beneath curved ceiling shadows.",
    "La piedra firme guarda calor parejo detrás de tu espalda cansada. No queda frío del bosque ni humedad en tu cuello seco. Tus exhalaciones salen largas y sin fuerza alguna. Delante suben líneas suaves hacia la sombra alta.",
    "El banco firme abriga tu espalda seca mientras cada exhalación larga suelta tus hombros frente a las líneas curvas que suben hacia la sombra."
)
add_scene(70,
    "Gently tilting your head back a tiny fraction against dry limestone, you let your eyes travel cleanly across the quiet interior without focusing tightly. Hearth ring, warm bench, clay bowl, and star wall stay comfortably near in rosy amber shadow. Every detail in tonight's story has found its calm resting place inside dry stone. Time slows almost completely.",
    None, None,
    "Tilting your head lightly against dry stone, you hold hearth, bench, clay cup, and star wall together in rosy amber shadow.",
    "Apoyas apenas la cabeza atrás contra la piedra seca del muro. Hogar, banco, taza y pared quedan cerca bajo la sombra tibia. Cada parte de tu viaje ya encontró su lugar tranquilo. El tiempo parece detenerse adentro.",
    "Apoyas apenas la cabeza en el muro seco reuniendo en una sola mirada el hogar, el banco, la taza y la pared de estrellas en sombra tibia."
)
add_scene(71,
    "One tiny ember shifts gently beneath soft white ash inside the stone circle, brightening the pale wall ahead for half a quiet breath before fading back. Across the far doorway, tropical rain drops catch faint silver glow without entering the chamber. Sitting calmly between distant rain and close fire warmth feels remarkably whole. Nothing asks you to stir.",
    "Todo está quieto y seguro adentro.", "Everything is still and safe inside.",
    "One ember shifts gently under white ash, warming the stone wall briefly while silent rain gleams harmlessly outside the far doorway.",
    "Una brasa pequeña se mueve despacio bajo la ceniza blanca del centro. Ilumina un segundo la pared clara antes de bajar otra vez. En la puerta lejana brilla suave la lluvia nocturna. Aquí dentro todo queda quieto y seguro.",
    "Una brasa se acomoda bajo la ceniza iluminando un instante la pared clara mientras la lluvia brilla afuera en la puerta lejana sin alterar la quietud."
)
add_scene(72,
    "Now the hillside climb, forest river, and calendar mysteries all rest quietly settled inside this sheltered room. You remain seated comfortably on warm stone beside low embers while fragrant cacao lingers peacefully nearby. Gradually letting your eyes lift toward the dry inner star chart, you spend the next unhurried minutes following pale carved sky lines by gentle firelight.",
    None, None,
    "With the climb and calendar mysteries settled in peace, you remain seated beside low embers looking toward the carved star chart.",
    "El camino largo y los misterios antiguos descansan ya en paz contigo. Sigues sentado cómodo en la piedra tibia junto a las brasas bajas. El aroma dulce del cacao queda cerca. Alzas despacio la vista hacia el cielo tallado en la pared.",
    "Con la subida y los enigmas antiguos ya en calma, permaneces sentado junto a las brasas bajas alzando despacio la mirada hacia las estrellas talladas en la pared."
)

# --- ACT 5 (073..090): Carved star wall & gentle ember observation
add_scene(73,
    "Turning your chin calmly toward the dry inner limestone wall, you let soft amber hearth glow guide your resting eyes. Smooth lime stucco and dressed stone stretch evenly across the far side without harsh glare or sharp cracks. Cut neatly into that pale wall sit thin lines carved by patient ancient hands. Rather than shining brightly, those slender grooves hold warm firelight softly.",
    None, None,
    "Facing the pale inner limestone wall, thin carved grooves hold soft amber firelight gently along their smooth protected bevels.",
    "Giras despacio el rostro hacia la pared interior de piedra clara. El estuco liso se extiende tranquilo sin grietas duras ni brillos fuertes. Líneas finas talladas por manos antiguas cruzan la roca seca. Guardan suave la luz tibia del fuego.",
    "Vuelves despacio el rostro hacia la pared interior donde líneas finas talladas en caliza seca guardan la luz ámbar de las brasas sin ningún brillo duro."
)
add_scene(74,
    "Tracing those pale markings effortlessly from your seat, you notice round carved star points linked smoothly by slender curved trails across the stone. No guide or spoken explanation is needed to follow the calm celestial map before you. Small carved dots mark quiet stars while thin grooves sketch slow paths gliding between them. Outside, storm clouds drift harmlessly past.",
    "Las estrellas son pequeñas y claras.", "The stars are small and clear.",
    "Round carved star points linked by slender stone trails form a calm indoor sky map while rain clouds pass silently outside.",
    "Sigues desde tu asiento los puntos redondos unidos por líneas curvas en la piedra. Ninguna explicación hace falta para ver ese mapa celeste. Puntos pequeños marcan estrellas quietas sobre el muro liso. Afuera siguen pasando las nubes altas.",
    "Sigues desde tu asiento los puntos redondos unidos por surcos finos como un cielo sereno grabado en piedra mientras las nubes pasan silenciosas afuera."
)
add_scene(75,
    "You study the carved stone heavens peacefully without rising to cross the room or touch the dry plaster. Centuries beneath this steep corbelled roof have kept every shallow edge silky smooth along the grain. Monsoon rain has never touched a single line here. Following one curved path upward toward higher stars feels just as unhurried as climbing the white road.",
    None, None,
    "From your seat, you follow dry carved lines kept smooth for centuries beneath the roof, traveling gently upward along the star path.",
    "Estudias en paz el cielo tallado sin levantarte del banco tibio. Siglos bajo este techo alto guardan lisos y limpios todos los bordes. La lluvia jamás tocó ninguna línea interior. Subes con la vista por un trazo fino hacia arriba.",
    "Observas el cielo tallado sin levantarte del asiento, viendo cómo siglos bajo el techo seco conservaron limpias las líneas por donde sube tranquila tu mirada."
)
add_scene(76,
    "Meanwhile, gentle warmth radiates quietly from the clay bowl resting beside your hand on the smooth limestone bench. Sweet toasted cacao rises gently between your collarbone and the dim amber hearth glow. Lifting the rounded vessel for one brief calming sip, you keep your eyes resting smoothly on the wall. Built specifically for rainy nights, this chart stays completely steady.",
    None, None,
    "Warmth lingers in the clay cacao bowl beside your hand as you take one calm sip while keeping your eyes on the star chart.",
    "El cuenco de barro guarda todavía calor suave junto a tu mano en el banco. Sube un olor dulce a cacao hacia tu pecho sereno. Tomas un sorbo breve sin apartar la vista del muro. Este cielo seco espera siempre quieto.",
    "El cuenco tibio acompaña tu mano en el banco mientras das otro sorbo calmo sin apartar los ojos de ese mapa celeste siempre sereno."
)
add_scene(77,
    "Soft orange coal light breathes slowly across pale carved rock, making tiny star hollows brighten slightly and fade back into warm shadow. Not a single rough chip or loose dust grain breaks the clean limestone surface. Watching those gentle pale dots from your warm stone seat takes almost zero effort from tired eyes. Slow breathing keeps easy pace with the coals.",
    "La pared es pálida y suave.", "The wall is pale and smooth.",
    "Slow breathing ember glow gently brightens tiny star hollows across clean pale limestone, asking zero effort from your resting eyes.",
    "La luz naranja respira lento sobre la roca clara y pálida. Cada pequeño punto brilla un momento y vuelve suave a la sombra. Ningún polvo suelto ensucia la pared limpia. Mirar desde el banco no cansa nada tus ojos.",
    "La luz naranja respira lenta sobre la caliza pálida haciendo aparecer y suavizarse los pequeños puntos sin exigir ningún esfuerzo a tus ojos."
)
add_scene(78,
    "Notice the quiet contrast between cool smooth plaster against your shoulder blades and mild hearth heat warming your knees. Solid mountain rock keeps your posture upright, relaxed, and completely supported without stiffness. Gentle vanilla fragrance floats lightly off the nearby cup in thin fading curls. Outside beyond the entrance, rainforest drops fall evenly into soft dark leaves.",
    None, None,
    "Cool smooth plaster supports your back while warm coals soothe your knees and faint vanilla steam fades near soft outdoor rain.",
    "El muro liso sostiene tu espalda firme mientras las brasas calientan tus rodillas. Un olor leve a vainilla y cacao sube en hilos finos cerca de ti. Afuera sigue cayendo lluvia pareja en las hojas oscuras. Todo descansa en orden.",
    "El estuco firme sostiene tu espalda mientras las brasas abrigan tus rodillas y el aroma leve a vainilla acompaña el sonido parejo de la lluvia exterior."
)
add_scene(79,
    "Across the pale inner wall, slender connected star lines curve patiently from lower masonry corners up toward the stepped vault arch. Even though night mist hides real constellations above the forest canopy, these calm lines stay clear and peaceful in amber light. Your blinking slows slightly as your gaze follows one soft curve after another. Nothing inside hurries.",
    None, None,
    "Slender connected star grooves sweep calmly up toward the corbelled arch while slow blinking follows each gentle curve across the wall.",
    "Líneas finas suben curvas desde abajo hacia la bóveda alta de piedra. Aunque la niebla oculta el cielo real afuera, este trazo queda claro en luz tibia. Tus ojos parpadean cada vez más despacio. Ninguna línea apura tu mirada.",
    "Surcos delgados suben curvos hacia lo alto de la bóveda manteniendo claro su orden en luz tibia mientras tus párpados parpadean más lento."
)
add_scene(80,
    "Resting two relaxed fingertips lightly against the smooth clay curve beside you, you feel gentle fading warmth inside fired earthenware. Taking one final tiny sip leaves sweet roasted cacao across your lips while the cup stays comfortably light. Overhead on roof tiles, steady tropical raindrops sound softer than whispered water. Inside, low embers paint calm gold across carved stone.",
    "El fuego sigue tranquilo adentro.", "The fire stays calm inside.",
    "Resting fingertips on the warm clay cup, you take one tiny sweet sip while distant roof rain sounds softer than whispered water.",
    "Tus dedos tocan suaves la curva tibia de barro junto a ti. Das un último sorbo pequeño con gusto dulce de cacao. Arriba sobre las losas la lluvia suena como un susurro muy bajo. Adentro, las brasas siguen pintando oro suave en la piedra.",
    "Con dos dedos sobre el barro tibio tomas un último sorbo dulce mientras la lluvia sobre el techo suena más baja que un susurro."
)
add_scene(81,
    "Each round carved star sits inside its neat little hollow like a smooth dark seed pressed gently into dry limestone clay. Rather than dazzling your sight, those muted pale dots invite your eyes to drift lazily from one cluster to the next. Lower back muscles sink deeper against the sturdy bench support. Outside, warm night water feeds tall valley trees.",
    None, None,
    "Muted carved star hollows invite your gaze to drift lazily between clusters while your back settles deeper against steady stone.",
    "Cada punto tallado descansa en su hueco liso como una semilla pequeña en piedra seca. En lugar de cansar la vista, invitan a mirar muy despacio. Tu espalda baja se apoya más cómoda en el muro. Afuera la lluvia sigue regando los árboles.",
    "Cada hueco redondo reposa sereno en la piedra invitando a tu vista a viajar despacio entre grupos de puntos mientras tu espalda se asienta más en el banco."
)
add_scene(82,
    "Near the lower right wall border, a winding ribbon of tiny carved dots curves gently like the black jungle river you crossed below. Higher up beside the vault shoulder waits a small neat rectangle resembling the glowing observatory doorway. Seeing high ridge and low river echoed quietly inside one stone wall feels unexpectedly comforting. Both forest and sanctuary belong together.",
    None, None,
    "Lower carved dots wind like the dark river crossing below while an upper rectangle echoes the glowing sanctuary doorway high above.",
    "Abajo a la derecha una fila curva de puntos recuerda el río oscuro del valle. Arriba cerca del techo aparece una marca pequeña igual a la puerta dorada. Ver río y refugio unidos en la misma pared da mucha paz. Todo forma una sola historia.",
    "Abajo, una hilera curva de puntos recuerda el río oscuro que cruzaste y arriba una marca pequeña evoca la puerta luminosa del refugio."
)
add_scene(83,
    "High near the center of the carved limestone sky sits one clean round circle cut slightly deeper and wider than every star around it. That slender carved trail winds patiently upward past smaller clusters before resting peacefully right beside this bright circle. Letting your eyes settle smoothly there, you hear one quiet coal whisper softly below. The whole climb finishes cleanly.",
    "Una estrella brilla en la piedra.", "A star shines on the stone.",
    "High near center wall, one larger carved circle ends the winding dot trail cleanly while a single coal whispers softly below.",
    "Arriba en el centro espera un círculo más grande y hondo que las otras estrellas. La senda fina sube despacio hasta terminar junto a esa marca clara. Miras ese punto alto mientras suena muy bajo una brasa. Todo el camino termina en calma.",
    "En lo alto del centro reposa un círculo mayor donde termina por fin el sendero de puntos tallados mientras una sola brasa susurra abajo."
)
add_scene(84,
    "Warmth from your recent sip rests comfortably inside your stomach, blending naturally with mild dry chamber heat around your shoulders. Every small finger loosens peacefully beside the smooth bench stone while breathing slows deeper. Ahead across pale plaster, the calm celestial carving remains completely unmoving in amber light. Outside, patient rainforest rain never blurs dry stone lines.",
    None, None,
    "Gentle cacao warmth settles inside while loose fingers rest beside the bench and dry carved stars remain unmoving in soft amber light.",
    "El calor suave del cacao descansa tranquilo dentro de tu pecho sereno. Tus dedos quedan flojos sobre el banco liso mientras respiras hondo. En la pared clara el mapa de estrellas sigue inmóvil en luz dorada. Afuera la lluvia jamás borra esta piedra.",
    "El calor amable del cacao reposa adentro mientras tus dedos quedan sueltos en el banco frente al mapa inmóvil que ninguna lluvia logra borrar."
)
add_scene(85,
    "Even when dying hearth coals breathe subtly up and soften again, the carved star lines stay completely still along dry limestone. Classic stonecutters shaped those bevels deliberately so gentle ember shifts never fractured their peaceful sky order. Allowing your focus to relax smoothly, you stop naming single dots or separate paths. Stone, warmth, and stillness remain gently together.",
    None, None,
    "Even as low coals breathe gently up and down, the carved stars stay steady along dry stone while your focus relaxes cleanly.",
    "Aunque las brasas suben y bajan suave su brillo, las líneas siguen quietas en la roca. Los antiguos cortaron cada surco para guardar orden tranquilo en la sombra. Dejas de contar puntos sueltos o trazos aparte. Piedra, calor y silencio quedan unidos.",
    "Aunque el resplandor de las brasas sube y baja suave, el cielo grabado permanece intacto y dejas de contar puntos para quedar solo con la piedra y el calor."
)
add_scene(86,
    "Fragrant roasted cacao lingers mildly inside the dry stone vault long after setting down the clay vessel beside your hip. Chest and ribs hold soothing warmth while your heavy shoulders sink lower without waking effort. Along the far limestone wall, pale star lines shimmer faintly whenever soft red coals settle beneath fine ash. Everything around your bench feels deeply settled.",
    "El cacao huele dulce y suave.", "The cacao smells sweet and soft.",
    "Mild roasted cacao aroma lingers inside the dry vault while heavy shoulders drop lower and star grooves shimmer faintly above pale ash.",
    "Un olor suave a cacao tostado sigue flotando dentro del cuarto seco. Tu pecho guarda calor cómodo y tus hombros bajan sin esfuerzo alguno. En la pared pálida las líneas toman luz tibia de la ceniza blanca. Todo alrededor queda muy sereno.",
    "El aroma dulce del cacao permanece en la bóveda seca mientras tus hombros caen pesados y la luz tibia roza el muro frente a la ceniza."
)
add_scene(87,
    "Letting your vision widen smoothly across the entire carved wall, you allow every small dot and delicate curve to merge gently together. All carved constellations soften into one peaceful amber pattern beneath steady firelight. Your eyelids blink slower until each calm closure lingers longer than the last. Distant rain across limestone tiles keeps effortless pace beside your breath.",
    None, None,
    "Widening your gaze lets every carved star merge into one gentle amber pattern while slow eyelids linger smoothly over roof rain.",
    "Abres suave la mirada sobre toda la pared blanca hasta unir los trazos juntos. Todas las estrellas forman un solo dibujo tibio bajo la luz baja. Tus párpados cierran cada vez más lento. La lluvia lejana acompaña tu respiro calmo.",
    "Suavizas la mirada sobre todo el muro hasta que los puntos se funden en un dibujo tibio mientras tus párpados tardan más en abrirse."
)
add_scene(88,
    "Across the smooth pale stucco floor, rich orange glow dims gradually as fine white ash spreads wider around outer hardwood coals. Even in softer ember light, steady comfort reaches cleanly across your dry boots and relaxed ankles. Not one cold draft crosses from the far rainy doorway into your sheltered corner. Resting upright against warm rock feels effortless.",
    None, None,
    "Orange hearth glow softens under spreading white ash while mild warmth reaches dry boots with zero cold drafts from the far doorway.",
    "Por el suelo liso baja la luz naranja mientras crece la ceniza blanca afuera de las brasas. Incluso más bajo, el calor llega cómodo hasta tus botas secas. Ningún aire frío entra desde la puerta lejana. Descansar contra la roca es muy fácil.",
    "Por el estuco liso se vuelve más suave la luz naranja al extenderse la ceniza blanca, abrigando tus botas sin ninguna ráfaga fría desde la entrada."
)
add_scene(89,
    "Far down the misty ridge below this dry observatory roof, warm rainforest rain continues bathing giant ceibas, cacao leaves, and limestone steps. None of those miles ask for waking memory now, only quiet gratitude for having arrived safely indoors. Inside thick corbelled stone, dry plaster, warm clay bowl, and low embers stay completely faithful. Your whole body welcomes deep stillness.",
    "Todo está en paz en la casa.", "Everything is at peace in the house.",
    "Down below in the dark valley, warm rain washes ceibas and stairs while dry stucco, clay cup, and embers guard your stillness.",
    "Abajo en la selva oscura la lluvia tibia sigue lavando ceibas y escalones blancos. Ningún cansancio de esa marcha pide ya atención tuya aquí adentro. Estuco seco, taza de barro y brasas fieles cuidan tu calma. Todo el cuerpo busca reposo.",
    "Abajo en la colina la lluvia sigue bañando ceibas y gradas mientras aquí dentro el estuco seco, el barro y las brasas fieles resguardan tu reposo."
)
add_scene(90,
    "Watching the silent star wall for one more calm breath, you notice how naturally both restless mind and tired eyes grow completely quiet. High along the carved sky line, every pale dot gleams softly without asking for words or movement. Your fingers rest open and empty beside the rounded clay bowl. Deep, gentle dusk gathers kindly near the upper vault ceiling.",
    None, None,
    "Watching the silent star wall one more slow breath, mind and eyes grow still while kind dusk gathers beneath the high vault ceiling.",
    "Miras el muro silencioso un respiro más mientras la mente y los ojos descansan juntos. Cada punto alto brilla suave sin pedir palabras ni movimiento. Tus manos quedan abiertas junto al barro liso. Una sombra amable baja del techo alto.",
    "Contemplas el muro silencioso un respiro más viendo aquietarse la mente mientras tus manos reposan abiertas junto al barro y baja una penumbra amable del techo."
)

# --- ACT 6 (091..108): Celestial stone map along vault arch & settling dusk
add_scene(91,
    "Along the right shoulder of the carved star wall, shallow dot clusters follow the stepped limestone vault upward into calm amber shadow. Where firelight thins out beneath higher corbel blocks, carved stone lines become soft whispers across pale rock grain. You follow one gentle groove softly toward the ceiling without lifting your chin. Everything inside this sanctuary settles naturally toward rest.",
    None, None,
    "Along the vault shoulder, shallow star clusters rise gently into soft ceiling shadow while carved grooves soften into pale rock grain.",
    "Por un lado de la pared, grupos finos de puntos suben hacia la sombra curva del techo. Donde baja la luz roja, los cortes quedan como susurros suaves en la roca. Sigues un trazo breve sin mover la cabeza. Todo adentro baja al descanso.",
    "A lo largo del muro lateral, pequeños grupos de puntos suben hacia la penumbra de la bóveda donde los surcos se vuelven susurros leves sobre la piedra pálida."
)
add_scene(92,
    "Sitting quietly beside the fading ring of hardwood embers, you sense how clean and still the chamber air remains hour after hour. Mild roasted cacao and warm dry limestone share the space peacefully without heavy smoke. Each steady breath cools softly along your lips and warms evenly inside your chest. Far outside, tropical rain weaves steadily through dark forest branches.",
    "El aire adentro es tibio y limpio.", "The air inside is warm and clean.",
    "Beside fading hardwood embers, clean dry air blends mild cacao and limestone peacefully while tropical rain flows outside through dark trees.",
    "Sentado junto a las brasas bajas sientes el aire del cuarto siempre limpio y tibio. Olor suave a cacao y piedra seca llenan el lugar sin humo alguno. Respiras sin prisa mientras afuera sigue la lluvia en las ramas. Reina una paz profunda.",
    "Sentado junto al aro que se apaga despacio sientes el aire interior limpio y tibio, con aroma leve a cacao y piedra seca mientras llueve en los árboles."
)
add_scene(93,
    "Along the lower margin of the inner wall, the smooth upper rim of the carved limestone bench meets dry floor plaster neatly without gaps. Resting both heels evenly across the warm stucco floor gives your ankles complete stillness. No stone pebble or damp spot touches your boots anywhere inside this vault. Simply staying seated right here feels effortlessly restorative.",
    None, None,
    "The smooth bench rim meets dry floor plaster neatly while your still heels rest comfortably across warm stucco without dampness or strain.",
    "Abajo en la pared, el banco liso toca el suelo blanco sin huecos ni polvo suelto. Tus talones descansan quietos sobre el estuco tibio y seco. Ninguna piedra dura ni agua fría molesta tus botas. Quedarse aquí sentado repara sin esfuerzo.",
    "Al pie del muro, el borde liso del banco une su piedra al estuco seco mientras tus talones reposan sin humedad ni esfuerzo alguno."
)
add_scene(94,
    "Beneath the high Maya corbel arch, amber ember light grows gentler as thick white ash softens the outer edge of every red coal. Thin warm reflections trace one soft outline along the fired clay cup beside your hip. Nothing glares sharply anywhere along the pale walls or ceiling slabs. Watching low firelight fade slowly feels wonderfully soothing for tired eyes.",
    None, None,
    "Beneath the high corbel arch, ash-softened embers cast gentle glow along the clay cup without sharp glare anywhere on pale stone.",
    "Bajo la bóveda alta la luz baja más mientras crece la ceniza blanca sobre las brasas. Un brillo débil dibuja la curva suave del barro junto a tu mano. Ninguna luz fuerte molesta ya la vista en el muro claro. Mirar el fuego calmo da mucho sueño.",
    "Bajo la bóveda alta se atenúa la luz al crecer la ceniza blanca sobre los carbones, dibujando apenas el perfil del barro sin herir la vista."
)
add_scene(95,
    "Occasionally a single bright star hollow near the upper carved arch catches one brief golden flicker from the shifting coals below. It shines gently like a distant hearth across dark valleys and softens quietly back into rock shadow. Neither your mind nor your hands need to hold onto any shape or name. Let each soft flicker come and fade freely.",
    "Una luz suave pasa por la piedra.", "A soft light passes over the stone.",
    "A single upper star hollow catches one brief golden flicker from low coals and settles smoothly back into quiet limestone shadow.",
    "De vez en cuando un hueco alto toma un brillo corto de oro desde las brasas bajas. Luce un instante como fuego lejano y vuelve pronto a la sombra de la roca. Tu mente nada tiene que guardar ni recordar ahora. Dejas pasar cada reflejo en paz.",
    "De cuando en cuando un punto alto recoge un destello dorado de las brasas y vuelve pronto a la sombra mientras dejas pasar todo en paz."
)
add_scene(96,
    "Warmth stored earlier inside the fired clay vessel keeps just enough gentle heat to warm your palm lightly if your fingers brush its curve. You have drunk enough sweet spiced cacao to leave your throat comfortable and chest relaxed. Beyond the far doorway shadow, dark rainforest trees drink warm night rain endlessly. Inside dry stone shelter, you need nothing else tonight.",
    None, None,
    "Fading heat inside the clay vessel warms a resting fingertip gently while rainforest trees drink rain outside your dry stone shelter.",
    "El calor que queda en la taza de barro abriga suave tus dedos si rozan su borde. Ya bebiste bastante cacao dulce para sentir paz cómoda en el pecho. Afuera tras la puerta los árboles beben lluvia tibia sin parar. Adentro nada te falta esta noche.",
    "El barro conserva aún calor amable al roce de tus dedos mientras afuera los árboles beben la lluvia interminable y adentro nada te falta."
)
add_scene(97,
    "Along the far stone wall edge, ancient horizon marks step quietly into soft brown dusk where hearth shadows meet thick limestone corners. Centuries of quiet keepers sat on benches just like yours watching rainstorms pass safely over jungle valleys. Without any spoken word across time, that shared stillness holds the room calm and protective. Breathing continues deeply and evenly.",
    None, None,
    "Horizon stone marks fade into brown dusk where centuries of quiet watchers once rested safely above rainy rainforest valleys.",
    "Al final de la pared las marcas antiguas entran en una sombra tibia y honda. Siglos de guardianes tranquilos descansaron igual en estos bancos secos sobre el valle. Sin decir palabra en el tiempo, esa misma calma protege todo el cuarto. Sigues respirando lento y parejo.",
    "En el extremo del muro los surcos entran en penumbra honda donde siglos de guardianes descansaron serenos sobre las lluvias del valle."
)
add_scene(98,
    "Letting both shoulders drop heavily toward your hips, you notice how completely your upper back melts against smooth dry plaster. Your neck feels loose enough to let your chin dip comfortably toward your collarbone without tension. Thick dry air inside the vault holds steady mild warmth around your wool coat. Outside, roof rain sounds slower and softer with every passing minute.",
    "Tus hombros bajan sin peso.", "Your shoulders drop without weight.",
    "Heavy relaxed shoulders settle lower against smooth plaster while loose neck muscles let warm air and slower roof rain wrap your rest.",
    "Dejas caer del todo tus hombros hacia las caderas sobre la piedra seca. Tu espalda descansa entera contra el estuco liso y limpio. El cuello queda flojo y suelto sin ninguna fuerza en la nuca. Afuera la lluvia del techo suena más lenta cada minuto.",
    "Sueltas por completo los hombros contra el estuco liso mientras el cuello se afloja sin peso y la lluvia del techo suena más lenta."
)
add_scene(99,
    "Down at the center of the floor, a broad blanket of powdery pale ash now rings the circular hearth smoothly from stone edge to coal heart. Only a low bed of cherry-red embers breathes calmly in the middle, giving steady mild warmth without flame. Every faint sound in the chamber belongs solely to quiet air and distant rain. Time stretches softly onward.",
    None, None,
    "Soft powdery ash rings the circular hearth smoothly around cherry-red coals radiating steady mild warmth across the silent stucco floor.",
    "Abajo en el centro, una manta suave de ceniza blanca rodea casi todo el hogar redondo. Solo un lecho bajo de brasas color cereza respira calmo en medio sin llama alguna. Cada sonido ligero del cuarto es solo aire quieto y lluvia lejana. El tiempo se alarga despacio.",
    "En el centro, ceniza blanca y fina rodea casi todo el hogar dejando solo un lecho rojo cereza que irradia abrigo constante sin llama."
)
add_scene(100,
    "Across the opposite corner near the doorway jamb, silver raindrops fall silently beyond dry stone threshold lines without touching the indoor floor. Looking briefly toward that wet grey veil makes your dry bench seat feel twice as snug and peaceful. Warm limestone beneath your legs holds mild evening heat steady until sunrise. Slowly your eyes return toward dimmer indoor walls.",
    None, None,
    "Silent silver drops fall past the dry threshold without touching the floor, making your warm indoor stone bench feel twice as snug.",
    "En la esquina opuesta junto a la puerta, gotas de plata caen en silencio fuera de la línea seca. Mirar ese velo húmedo afuera hace sentir doble abrigo aquí adentro. La piedra bajo tus piernas guarda calor parejo hasta el alba. Tu vista vuelve suave al cuarto oscuro.",
    "Más allá de las jambas la lluvia cae sin tocar el suelo interior, haciendo más grato el abrigo seco del banco hasta el alba."
)
add_scene(101,
    "Thin fading curls of pale wood ash glow softly orange along the base of the carved star wall whenever deeper embers settle inside. Those quiet shadows erase sharp boundaries between floor plaster, bench edge, and stepped ceiling vault. Everything inside this limestone observatory blends peacefully into one warm, sheltering dusk. Resting here takes zero waking focus from your mind.",
    "La sombra cubre las paredes.", "Shadow covers the walls.",
    "Soft shadows erase sharp lines between plaster, bench, and stepped ceiling vault, blending the observatory smoothly into warm sheltering dusk.",
    "Sombras calmas borran los bordes duros entre suelo, banco y bóveda alta de piedra. Todo el interior del observatorio se junta en una sola penumbra tibia y segura. Descansar aquí no pide atención ni esfuerzo de la mente. Solo queda paz honda en la piedra.",
    "Las sombras suaves borran los bordes entre suelo, banco y bóveda fundiendo todo el interior en una penumbra tibia que no pide esfuerzo alguno."
)
add_scene(102,
    "Resting both knees completely slack beside the warm stone hearth edge, you feel pleasant heaviness gathering naturally through thighs, calves, and ankles. Every damp thread along your coat sleeves dried long ago inside mild wood-ember heat. Only pure clean air warmed gently by limestone and faint roasted cacao surrounds your resting body. Breathing settles into slow quiet depth.",
    None, None,
    "Pleasant heaviness gathers softly through loose knees, calves, and ankles while dry coat sleeves rest in mild cacao-scented air.",
    "Con ambas rodillas flojas sientes un peso bueno y suave bajar por tus piernas y tobillos. Toda humedad de tu abrigo se secó ya hace mucho tiempo junto al calor limpio. Aire tibio con leve olor a cacao rodea tu cuerpo quieto. Tu respiro baja hondo y lento.",
    "Con las rodillas flojas sientes bajar un peso amable por piernas y tobillos mientras tu abrigo ya seco reposa en aire tibio con leve aroma a cacao."
)
add_scene(103,
    "Above the circular curb, tiny glowing flecks along red coals dim gracefully from bright amber down to soft deep rose beneath white ash. That quiet lowering of hearth light feels like somebody drawing a dark cotton blanket across the room. Your eyes stay half-relaxed without searching for details along distant carvings. Warm darkness feels completely welcoming inside thick walls.",
    None, None,
    "Red coals dim gracefully from amber to deep rose beneath pale ash like someone drawing a soft dark blanket across the quiet vault.",
    "Sobre el aro de piedra, las brasas pasan de color naranja claro a un rojo suave bajo la ceniza. Ese descenso lento de la luz parece una manta oscura y blanda sobre el cuarto. Tus ojos quedan medio cerrados sin buscar figuras lejos. La oscuridad tibia acoge muy bien.",
    "Sobre el hogar los carbones bajan del naranja al rojo profundo bajo la ceniza, como si alguien tendiera una manta tibia y oscura sobre la cámara."
)
add_scene(104,
    "Even the faint reflection along the smooth earthen cacao cup shrinks now to a slender dull amber arc beside your resting thigh. Inside dry vaulted limestone, stillness grows heavier, warmer, and noticeably sweeter around your shoulders. Distant rainforest canopy leaves catch rain steadily miles across dark hills. You stay completely sheltered here in calm night stone.",
    "La luz es muy débil ahora.", "The light is very dim now.",
    "Only a slender amber arc glints on the clay cacao cup as heavy warm stillness deepens inside the stone vault while rainforests drink rain.",
    "Incluso el brillo en el barro liso de la taza baja hasta ser un hilo débil y tibio. Dentro de la piedra curva el silencio crece más tibio y suave sobre tus hombros. Lejos en las colinas la selva sigue bebiendo lluvia nocturna. Aquí descansas seguro bajo la roca.",
    "Hasta el reflejo en la taza de barro se vuelve un hilo tenue mientras la quietud se vuelve más tibia y profunda bajo la bóveda protectora."
)
add_scene(105,
    "Unclenching your jaw slightly inside warm dim light, you notice your tongue resting softly against the floor of your quiet mouth. Tiny muscles across your temples and brow smooth completely flat without asking for effort. Hands lie light and open beside the earthen bowl along the bench stone. Nothing anywhere inside the room needs watching or counting anymore.",
    None, None,
    "Jaw unclenched and brow smooth in dim warm dusk, open hands rest light beside the clay bowl with nothing left to count or watch.",
    "Sueltas apenas la mandíbula en la penumbra tibia y dejas la frente del todo lisa. Tus manos quedan abiertas y ligeras junto al cuenco de barro en el banco. Ningún músculo trabaja ahora en tu cara tranquila. Ya nada queda por mirar ni contar.",
    "Aflojas la mandíbula en la penumbra tibia dejando lisa la frente y abiertas las manos junto al cuenco, sin nada más que mirar ni contar."
)
add_scene(106,
    "Low along the floor edge beside the circular curb, soft powdery ash keeps every sleeping coal safely tucked inside warm silence. Faint honey warmth floats calmly upward through dry vault air to brush gently past your cheeks. Outside across wide leaves, warm mountain showers sound like soft breath rising and falling far away. Every corner around your seat grows deeply peaceful.",
    None, None,
    "Powdery white ash tucks sleeping coals into silence while faint honey warmth rises past your cheeks and distant leaves breathe in warm rain.",
    "Abajo junto al borde del hogar, la ceniza fina guarda en silencio cada brasa dormida. Sube apenas un calor suave por el aire seco hasta rozar tus mejillas. Afuera sobre hojas anchas la lluvia suena como un respiro lejano. Cada rincón queda muy quieto.",
    "Junto al aro del hogar la ceniza guarda dormidas las brasas mientras un calor tenue roza tus mejillas y afuera la lluvia suena como un respiro lejano."
)
add_scene(107,
    "Looking calmly out one more moment across the dim circular hearth toward the rainy doorway frame, you sense complete safety inside thick walls. Nothing outside darkens your warm bench stone or rushes inside through wet air. Your chest lifts easily on one unhurried breath and settles peacefully back down. Soon even that distant doorway fades softly from view.",
    "El refugio es calmo y seguro.", "The shelter is calm and safe.",
    "One calm glance across the dim hearth toward the rainy doorway confirms complete safety inside dry walls as one slow breath settles.",
    "Echas una última mirada tranquila por el hogar tenue hacia la puerta lluviosa y lejana. Nada de afuera toca tu banco seco ni turba el aire tibio de adentro. Tu pecho sube sin prisa en un respiro hondo y baja en paz. Pronto hasta esa puerta se borra suave.",
    "Miras una vez más por el hogar tenue hacia la puerta lejana sintiendo abrigo completo adentro mientras un respiro hondo desciende en calma."
)
add_scene(108,
    "Warmth from limestone bench, fading embers, and fragrant cacao lingers steadily around you while night deepens completely across the mountain ridge. Every high star groove along the far interior wall softens smoothly into dusk shadow. Letting heavy eyelids sink gently toward rest feels completely natural now. Safe inside dry stone vaulting, you settle deeper toward quiet night.",
    None, None,
    "Warmth from stone, fading embers, and cacao holds you steady as star grooves melt into dusk and heavy eyelids sink naturally toward rest.",
    "El calor del banco, las brasas bajas y el cacao dulce te acompañan al caer honda la noche. Cada trazo alto en la pared se funde suave en sombra amable. Dejar bajar los párpados pesados resulta ahora tan natural como respirar. Descansas hondo dentro del cuarto de piedra.",
    "El abrigo del banco, las brasas bajas y el cacao te envuelven cuando las líneas del muro se funden en sombra y tus párpados caen pesados."
)

# --- ACT 7 (109..126): Bench & embers, deepening rest (slow tempo 0.80, pauses up to 2.0)
add_scene(109,
    "Seated peacefully along the low carved limestone bench, you feel warm stone supporting your thighs and lower spine without any hard seam. In front of your boots, low red hardwood coals glow dimly beneath a thick coat of soft pale ash. Beside your knee waits the quiet clay cacao bowl, still faintly warm. Rain remains distant outside the far doorway.",
    None, None,
    "Seated along the warm limestone bench, you face low ash-covered coals in front with the clay bowl nearby and rain far outside.",
    "Sentado en paz en el banco bajo de caliza sientes la piedra tibia bajo tus piernas. Delante de tus botas brillan bajas las brasas rojas bajo ceniza espesa. Junto a tu rodilla espera tranquila la taza de barro. La lluvia queda muy lejos en la puerta.",
    "Sentado en el banco bajo sientes la piedra tibia sosteniendo tu cuerpo frente a los carbones cubiertos de ceniza, con la taza cerca y la lluvia lejos."
)
add_scene(110,
    "Mild heat drifts gently upward from the quiet hearth ring, warming ankles and hands slowly without ever feeling dry or sharp. Every tiny sound of damp trail air faded long ago into smooth vault stillness. Letting both forearms settle heavy upon your lap lets every shoulder knot unwind completely. Listening to soft roof rain feels effortless and deeply comforting.",
    "El fuego es bajo. La noche es suave.", "The fire is low. The night is gentle.",
    "Mild hearth warmth reaches your ankles and loose hands effortlessly while roof rain settles above the quiet dry stone vault.",
    "Calor suave sube lento del aro tranquilo y abriga tus tobillos y manos sueltas. Todo frío del sendero quedó atrás hace mucho en el silencio seco. Tus brazos caen pesados sobre tu regazo al soltar los hombros. Oír la lluvia en el techo da calma honda.",
    "Calor manso sube del hogar para abrigar tus tobillos y manos flojas mientras la lluvia del techo resuena suave arriba."
)
add_scene(111,
    "A thin wisp of gentle warmth rises off the quiet clay bowl beside you, carrying only the faintest trace of sweet vanilla cacao. There is no sharp woodsmoke, draft, or bright light anywhere inside this corbelled stone room. Every carved wall slab holds steady peaceful evening heat like an old shelter keeping watch. Simply breathing slowly fills your chest with quiet ease.",
    None, None,
    "Faint sweet cacao warmth lingers near the clay bowl inside this smokeless limestone vault while calm steady air fills your slow breath.",
    "Un rastro leve de calor sube junto al cuenco de barro con olor suave a vainilla y cacao. No hay humo picante ni ráfaga alguna dentro de la bóveda curva. Cada losa gruesa guarda calor amable como un refugio fiel. Respirar despacio llena el pecho de calma.",
    "Un rastro tenue de aroma a cacao y vainilla flota junto a la taza sin humo ni brisas mientras respiras tranquilo bajo la bóveda fiel."
)
add_scene(112,
    "Your wool sleeves rest dry, light, and soft across your wrists now that earlier rainforest moisture has lifted completely into warm room air. Resting your palms lightly open with thumbs relaxed uncurls every small finger naturally. Below your heels, smooth lime stucco holds steady gentle heat from hours of hardwood coals. Nothing inside this quiet observatory asks you to sit up straight.",
    None, None,
    "Dry light sleeves rest along relaxed wrists while open palms uncurl naturally above stucco floor holding steady warmth from hardwood coals.",
    "Las mangas secas descansan ligeras sobre tus muñecas ya tibias y cómodas. Dejas las palmas abiertas para soltar cada dedo cansado sin fuerza. Bajo tus talones el estuco liso guarda calor parejo de horas de brasas. Nada aquí te pide mantener postura dura.",
    "Tus mangas ya secas descansan suaves sobre muñecas tibias y los dedos se abren sin tensión sobre el estuco templado."
)
add_scene(113,
    "Across the dark stucco floor, faint cherry highlights flicker scarcely an inch whenever deep coals settle peacefully under pale ash. Shadows along the carved wall barely stir, wrapping bench, bowl, and stone ceiling in cozy dusk. Beyond the distant rectangular entrance, warm night rain gleams dimly like soft silver thread against dark leaves. Indoor air stays remarkably mild and still.",
    "La casa es tranquila y segura.", "The house is quiet and safe.",
    "Scarcely moving cherry highlights leave carved walls in cozy dusk while silver rain gleams silently only inside the distant open doorway.",
    "Por el suelo oscuro pasan reflejos rojos apenas visibles cuando se asienta la ceniza. Las sombras en el muro casi no se mueven dentro de la penumbra tibia. Lejos en la puerta brilla tenue la lluvia nocturna como plata. Adentro la casa sigue tranquila y segura.",
    "Reflejos rojos apenas perceptibles respiran sobre el suelo mientras la lluvia brilla lejana en la puerta sin rozar tu penumbra segura."
)
add_scene(114,
    "Notice how quiet your breathing has become inside dry stone shelter compared with the long misty climb up wet stairs. Each gentle inhale moves through your nose almost silently without waking effort. Long smooth exhales carry away every last trace of daytime planning or hurry. Heavy calves lean easily against smooth bench limestone while warmth settles deeper inside.",
    None, None,
    "Your quiet breathing slows effortlessly inside dry stone shelter as long smooth exhales carry away daytime thought beside warm limestone.",
    "Notas qué quieto suena tu respiro adentro en comparación con la subida por la selva. Cada entrada de aire pasa por tu nariz casi sin ruido. Las salidas largas llevan lejos todo cuidado o prisa del día. Tus piernas pesan suaves contra el banco tibio.",
    "Tu respiración suena apenas dentro del refugio seco mientras cada exhalación larga disipa el resto del día junto a la caliza tibia."
)
add_scene(115,
    "Slowly lifting your heavy gaze across the circular curb, you see the distant open doorway framed softly in deep indigo night. Out across wet mountain trails, warm rain keeps falling steadily without needing your eyes or steps anymore. Having dry corbelled limestone between your shoulders and the storm brings quiet, effortless comfort. Soon your eyelids drift lazily lower again.",
    None, None,
    "Across the dim hearth, the distant doorway shows deep indigo rain outside dry corbelled stone, deepening cozy comfort around your shoulders.",
    "Alzas apenas la mirada pesada por encima del hogar hacia la puerta lejana. Afuera sigue cayendo lluvia pareja en el azul oscuro de la noche. Tener piedra gruesa y seca sobre tus hombros trae un alivio muy hondo. Tus párpados vuelven a bajar suaves.",
    "Miras apenas más allá del hogar hacia el rectángulo azul de la lluvia sabiendo que nada mojado entra bajo la piedra seca que te cobija."
)
add_scene(116,
    "Resting one forearm softly along the smooth warm edge of the carved bench, you feel lingering afternoon heat stored inside dense mountain stone. Unlike cold marble or sharp tile, natural Maya limestone stays pleasantly mild under bare wrists. Faint cocoa fragrance from the earthen bowl nearby blends smoothly with clean ash. Every sensation around you feels gentle and unhurried.",
    "La piedra es tibia al tacto.", "The stone is warm to the touch.",
    "Dense mountain limestone holds mild pleasant warmth beneath your bare wrist while faint cocoa and clean ash soothe every quiet sensation.",
    "Apoyas un brazo sobre el borde liso del banco tallado en roca. La caliza natural guarda calor amable sin resultar fría bajo tu muñeca desnuda. Olor leve a cacao se mezcla en paz con la ceniza limpia. Todo lo que sientes ahora es suave.",
    "Apoyas el antebrazo en la caliza natural que conserva un calor amable bajo tu muñeca entre aromas leves de cacao y ceniza limpia."
)
add_scene(117,
    "Far across the shadowed floor, only the nearest edge of the carved star wall stays faintly visible in soft ember dusk. Fine dots and slender horizon grooves melt gently into warm brown stone without asking for attention. Watching that dim background blur peacefully lets your eyes stop focusing sharply on anything. Deep calm fills the space between brow and temples.",
    None, None,
    "Across the shadowed room, faint star grooves melt gently into warm brown stone so your eyes can stop focusing sharply anywhere.",
    "Al otro lado del suelo oscuro solo un borde del muro tallado sigue visible en sombra. Puntos finos y surcos largos se funden suave en la piedra marrón. Dejar que el fondo quede borroso descansa mucho la vista cansada. Calma honda llena tu frente.",
    "Al otro lado del suelo oscuro los surcos del muro se funden con la piedra parda para que tus ojos suelten por fin cualquier enfoque."
)
add_scene(118,
    "Once more you let your fingers brush lightly along the smooth outer rim of the clay bowl resting undisturbed on stone beside you. Faint remaining warmth greets your skin like a quiet ember tucked safely inside baked earth. No sip is needed anymore, only knowing that warm shelter sits right beside your open hand. Everything feels peacefully settled for night.",
    None, None,
    "Brushing the warm rim of the clay bowl once more, you feel quiet baked-earth comfort resting gently right beside your open hand.",
    "Tus dedos rozan una vez más el borde tibio de la taza quieta en el banco. Queda en el barro cocido un resto suave de abrigo tranquilo. Ya no hace falta beber nada más esta noche. Basta sentir ese refugio calmo al lado de tu mano abierta.",
    "Tus dedos rozan por última vez el borde tibio de la taza quieta en la piedra sintiendo solo el abrigo sereno del barro junto a tu mano."
)
add_scene(119,
    "Steadily, pale white ash thickens softly across the circular hearth until red coals glow only along quiet hidden seams underneath. Less visible light means even deeper dusk soothing every wall and ceiling vault around your seat. Yet warm radiant comfort lingers easily inside dry stone air. Letting your chin dip slightly feels completely safe and heavy with rest.",
    "El fuego baja más. Todo descansa.", "The fire drops lower. Everything rests.",
    "Pale white ash thickens quietly across the hearth while deeper warm dusk soothes walls and ceiling into effortless resting stillness.",
    "Poco a poco la ceniza blanca crece suave sobre todo el hogar redondo. El brillo rojo queda escondido apenas en líneas bajas y calmas. Menos luz trae una sombra tibia más honda sobre muros y techo. Todo descansa seguro en calor parejo.",
    "La ceniza blanca cubre despacio el hogar dejando solo hilos rojos escondidos y una penumbra aún más tibia y honda sobre la bóveda."
)
add_scene(120,
    "Outside the thick observatory vault, steady tropical raindrops continue sliding off projecting cornices and down dark stone terrace steps. Inside your dry sanctuary, that quiet distant drumming slows down into one continuous, comforting hush. No sharp crackle, bird cry, or sudden step breaks the peaceful midnight rhythm. Every muscle along your back rests heavier against limestone.",
    None, None,
    "Roof rain slows into one continuous comforting hush outside dry thick stone while every back muscle rests heavier against smooth limestone.",
    "Afuera del muro grueso la lluvia tibia sigue cayendo por las cornisas y gradas oscuras. Adentro ese ruido lejano se vuelve un susurro parejo y muy blando. Ningún chasquido duro ni paso rompe el ritmo calmo de medianoche. Tu espalda descansa entera.",
    "Afuera el agua resbala por las cornisas y adentro ese sonido lejano se vuelve un susurro continuo que acuna tu espalda contra la piedra."
)
add_scene(121,
    "Notice how softly weight gathers into both calves and heels while your boots rest motionless upon the warm dry plaster floor. Miles of damp rainforest road, ceiba root, stone stair, and bridge sit far behind you like calm settled dreams. None of that distance needs revisiting with waking effort tonight. You are already home inside warm stone stillness.",
    None, None,
    "Pleasant heaviness gathers in still heels upon warm dry floor while earlier forest paths rest peacefully behind like settled quiet dreams.",
    "Notas cómo baja un peso amable a tus pantorrillas y talones quietos. El camino blanco, la ceiba, la escalera y el puente quedan ya atrás como un sueño sereno. Ninguna distancia pide esfuerzo alguno esta noche. Estás ya seguro dentro de la piedra tibia.",
    "Un peso amable desciende a tus pies inmóviles mientras el camino blanco, la ceiba y el puente reposan ya detrás como un recuerdo tranquilo."
)
add_scene(122,
    "Closing your eyes halfway beneath the quiet vaulted roof, you still sense soft cherry ember heat resting steadily across your knees. Thin ash covers almost every red trace now without cooling the gentle shelter around your shoulders. Faint vanilla cacao aroma drifts slower through completely still air. Breathing follows one long, deep ocean-like rise and fall.",
    "Cierras los ojos en paz y silencio.", "You close your eyes in peace and silence.",
    "With eyes half closed beneath the vault, mild ember warmth stays across your knees while vanilla scent floats through completely still air.",
    "Cierras los ojos a medias bajo el techo curvo de piedra seca. Sientes todavía calor dulce de brasas sobre tus rodillas quietas. Un rastro fino de vainilla flota en el aire inmóvil. Tu respiro sigue un ritmo largo en paz y silencio.",
    "Con los ojos semicerrados sientes aún el calor suave sobre tus rodillas y el leve aroma de vainilla flotando en el aire inmóvil."
)
add_scene(123,
    "Without any hurry to sleep or force thoughts away, you simply sit safely held between smooth warm stone and slow evening breath. Every tiny tension around your ribs loosens neatly on each easy exhale. Distant rainwater whispers steadily down in the valley jungle below the ridge. Inside dry vaulting, deep quiet stillness closes gently around your bench.",
    None, None,
    "Without hurrying sleep, you sit held smoothly between warm stone and slow breath while valley rain whispers peacefully far below.",
    "Sin apurar el sueño ni forzar la mente descansas entre piedra tibia y respiro lento. Cada salida de aire suelta un poco más el pecho calmo. Allá abajo en el valle oscuro susurra suave la lluvia. Adentro te envuelve una quietud honda.",
    "Sin apurar el sueño reposas entre la piedra tibia y el respiro lento mientras la lluvia susurra muy abajo en el valle oscuro."
)
add_scene(124,
    "One tiny ember pops fainter than a falling leaf inside soft ash, sending a brief warm glow across the clay bowl before settling silent. Not even a finger moves across your open lap in response. Everything in this vaulted observatory knows how to rest completely motionless through deep night. Warm dusk holds steady until dawn.",
    None, None,
    "A faint whisper inside white ash warms the clay cup briefly before sinking silent as deep motionless night settles through the vault.",
    "Una brasa suena más bajo que una hoja al caer bajo la ceniza blanca. Da un brillo breve al barro liso antes de quedar callada. Ni un dedo se mueve en tu regazo quieto. Todo en la bóveda sabe descansar inmóvil en la noche.",
    "Una brasa suena más leve que una hoja bajo la ceniza y se apaga en silencio mientras toda la cámara reposa inmóvil."
)
add_scene(125,
    "Gentle radiant warmth stays evenly balanced across your shoulders, back, and boots without shifting or growing cool. Behind your left shoulder, the stone wall feels completely steady and protective against mountain midnight. Farther out, wet jungle canopy leaves keep soft natural rhythm under dark skies. Inside your quiet body, every muscle rests ready for deeper night stillness.",
    "Tu cuerpo descansa en calor suave.", "Your body rests in gentle warmth.",
    "Balanced gentle heat holds shoulders, back, and still boots steady while mountain limestone shelters you effortlessly for deeper rest.",
    "Calor parejo y amable abriga tus hombros, tu espalda y tus botas quietas. Detrás de ti el muro grueso de piedra protege contra la noche alta. Afuera la selva húmeda sigue su ritmo blando bajo el cielo oscuro. Tu cuerpo descansa en calor suave.",
    "Calor parejo envuelve tus hombros, espalda y pies inmóviles bajo el muro protector mientras tu cuerpo entra en reposo más hondo."
)
add_scene(126,
    "Now almost all visible glow fades peacefully into warm ember twilight across pale floor plaster and low carved wall lines. Only quiet presence remains beside the hearth ring, warm clay cup, and dry stone vaulting above. Letting your focus drift comfortably dark behind heavy eyelids, you step calmly into the final peaceful watch of tonight.",
    None, None,
    "Ember twilight dims smoothly over floor plaster, clay bowl, and carved wall lines as heavy eyelids drift calmly into deep night quiet.",
    "Casi toda luz baja suave hasta quedar en una penumbra tibia sobre el suelo. Solo quedan cerca el aro limpio, la taza de barro y el techo seco. Tus párpados pesados caen del todo hacia el descanso. Entras en la calma honda de la noche.",
    "La luz se recoge en penumbra tibia sobre el estuco, la taza y el muro mientras tus párpados pesados caen hacia la calma profunda."
)

# --- ACT 8 (127..144): Deep vault quiet, ember twilight, minimal motion
add_scene(127,
    "Look once softly across the dim limestone vault deep at night before letting your eyelids rest completely shut. Faint ash-softened red coals breathe evenly inside the stone circle without bright flicker. Beside you on the warm bench sits the quiet clay vessel in soft shadow. Along the far interior wall, carved star lines hold peaceful amber twilight.",
    None, None,
    "In deep night vault stillness, ash-veiled red coals glow dimly beside the resting clay cup and star-cut wall in soft amber shadow.",
    "Miras una vez suave toda la bóveda silenciosa ya muy entrada la noche. Brasas bajas bajo ceniza blanca respiran calmas en el centro oscuro. A tu lado descansa la taza de barro en sombra blanda. Al fondo las líneas de estrellas guardan penumbra tibia.",
    "Observas con suavidad toda la bóveda en la noche honda, con brasas veladas bajo ceniza, la taza en penumbra y las estrellas talladas en sombra tibia."
)
add_scene(128,
    "Deep crimson warmth beneath white ash lingers scarcely bright enough to trace the curved rim of the circular stone hearth. Everything sharp along walls and corners dissolves cleanly into rich warm stone dusk. Not a stray spark touches dark air around your resting bench. Inside this dry shelter, darkness itself feels mild, cozy, and deeply welcoming.",
    "La luz roja es muy suave ahora.", "The red light is very soft now.",
    "Low crimson warmth under pale ash outlines only the circular hearth curb while dry darkness feels mild, cozy, and welcoming inside.",
    "El brillo rojo bajo la ceniza apenas dibuja ya el borde curvo del hogar. Todo filo duro en los muros desaparece dentro de una penumbra cálida. Ninguna chispa salta en el aire quieto. Aquí dentro la luz roja es muy suave ahora.",
    "El resplandor bajo la ceniza apenas delinea el aro del hogar mientras los ángulos duros se borran en una oscuridad tibia y acogedora."
)
add_scene(129,
    "Along your relaxed spine, dry limestone radiates steady comforting heat absorbed gently throughout the evening fire. Both ankles feel wonderfully heavy and still beside the dark plaster floor. No cold draft moves across your neck or sleeves from the far shadowed doorway. Everything around your bench holds the gentle equilibrium of an ancient mountain sanctuary.",
    None, None,
    "Steady limestone heat warms your relaxed spine while heavy ankles rest still with zero drafts coming from the shadowed doorway.",
    "Por tu espalda suelta la caliza seca da calor suave guardado durante toda la noche. Tus tobillos pesan tranquilos sobre el estuco oscuro del suelo. Ningún viento frío cruza desde la puerta en sombra. Todo guarda el reposo fiel de la montaña.",
    "La caliza seca irradia calor amable a tu espalda mientras tus tobillos reposan pesados sin que cruce ninguna brisa desde la puerta sombría."
)
add_scene(130,
    "Out across the vaulted stone roof overhead, tropical rain softens into an even whisper too smooth to measure in separate drops. Listening passively lets roof rain, quiet hearth heat, and slow breathing merge into one calm sensation. There is no boundary left between dry shelter and peaceful night air. Every waking thought fades easily away.",
    None, None,
    "Overhead roof rain merges seamlessly with hearth warmth and slow breathing into one continuous peaceful sensation inside dry stone shelter.",
    "Sobre el techo curvo la lluvia nocturna se vuelve un susurro parejo y liso. Ya no cuentas gotas sueltas en la altura oscura. Lluvia, calor tibio y respiro lento se unen en una sola calma. Todo pensamiento del día se apaga suave.",
    "Sobre la bóveda alta la lluvia se vuelve un susurro continuo que se funde con el calor del hogar y tu respiración lenta."
)
add_scene(131,
    "Even the faint scent of roasted cacao from the resting cup softens gently into clean dry stone and warm hardwood ash. Your open hands lie motionless upon your knees without a hint of grip or stiffness. Cheeks and temples remain comfortably cool while mild hearth air wraps your chest. Simply sitting in quiet darkness feels completely restorative.",
    "El cuarto guarda calor y paz.", "The room keeps warmth and peace.",
    "Soft cacao scent blends into dry stone and clean ash while motionless hands rest open in cozy darkness wrapping your quiet chest.",
    "Hasta el olor dulce del cacao se vuelve suave junto a la piedra seca y la ceniza tibia. Tus manos abiertas quedan inmóviles sobre las rodillas sin tensión. Tu cara siente aire sereno y suave. El cuarto guarda calor y paz.",
    "El aroma leve de cacao se funde con la piedra seca y la ceniza mientras tus manos abiertas descansan inmóviles en la penumbra abrigada."
)
add_scene(132,
    "Far along the shadowed interior wall, slender carved star lines disappear almost entirely beneath gentle dusk as ash deepens over center coals. Only a soft hint of ancient sky pattern lingers behind peaceful memory without needing light to read. Outside in dark jungle valleys, giant ceibas guard damp mossy roads calmly. Inside dry rock, night keeps unbroken stillness.",
    None, None,
    "Carved star lines melt into soft dusk as ash deepens over coals while distant ceibas stand calmly outside in warm valley rain.",
    "Al fondo de la pared oscura las líneas de estrellas casi desaparecen ya bajo la sombra. Solo queda un recuerdo dulce del dibujo antiguo en tu mente tranquila. Afuera en el valle las ceibas cuidan el camino mojado. Adentro reina silencio entero.",
    "En el muro oscuro los trazos de estrellas se desvanecen en penumbra mientras afuera las ceibas velan los caminos mojados bajo la lluvia mansa."
)
add_scene(133,
    "Letting your eyelids close softly and completely now, you hold warm stone comfort effortlessly inside quiet dark. Faint rosy glow stays barely visible behind closed lashes for a moment before sinking into soft velvet night. Nothing in this vaulted room requires waking sight anymore. Warmth around your shoulders feels completely steady and patient.",
    None, None,
    "With eyelids closed softly now, faint rosy warmth dissolves into velvet night while steady stone comfort holds your shoulders calmly.",
    "Dejas cerrar del todo los párpados con suavidad ahora. Un calor rojo y débil queda un segundo detrás de tus ojos cerrados. Pronto todo entra en noche blanda y terciopelo oscuro. Tu abrigo de piedra sigue firme y paciente.",
    "Cierras por completo los párpados con suavidad mientras el último resplandor rosado se disuelve en noche mansa alrededor de tus hombros."
)
add_scene(134,
    "Beneath your still palms, woven fabric across your knees feels soft, warm, and pleasantly familiar in midnight stillness. Every slow inhale fills your lungs halfway without effort before drifting gently out twice as long. Jaw muscles drop loose completely so teeth never touch. Deep calm flows smoothly down through forearms, fingers, calves, and toes.",
    "Respiras lento en la oscuridad.", "You breathe slowly in the darkness.",
    "Motionless hands rest on warm cloth as effortless breath slows and relaxed jaw, arms, and legs sink deeper into midnight stillness.",
    "Bajo tus palmas quietas la tela descansa tibia y blanda en la medianoche. El aire entra sin fuerza y sale mucho más largo y suave. Tu mandíbula queda floja sin apretar nada. Respiras lento en la oscuridad.",
    "Bajo tus palmas inmóviles la tela permanece tibia mientras tu respiración se alarga sin esfuerzo y todo el cuerpo se afloja en la oscuridad."
)
add_scene(135,
    "Once more, far beyond the dark doorway threshold, warm tropical drops trickle softly off fern tips into wet mountain moss. Inside thick Maya stonework, not even the faintest damp mist crosses the dry plaster rim. Hearing gentle rain outside makes warm dry shelter inside feel infinitely cozy. You rest safely above wet valleys in complete calm.",
    None, None,
    "Far beyond the dry doorway rim, soft fern drops feed mossy earth while warm dry shelter keeps every inside corner cozy.",
    "Más allá de la puerta oscura gotas tibias caen despacio de los helechos al musgo húmedo. Ninguna gota ni niebla entra por el suelo seco de piedra. Oír la lluvia afuera hace más dulce el abrigo de aquí adentro. Descansas seguro sobre el valle.",
    "Más allá del umbral seco la lluvia riega los helechos del valle sin cruzar jamás la piedra seca que hace más hondo tu abrigo."
)
add_scene(136,
    "Around the circular stone hearth, sleeping hardwood embers glow only deep underneath a soft silver blanket of fine ash. Mild comfortable heat stays even across your boots and knees without waking brightness. Quiet vaulted walls hold warmth cleanly like cupped hands shielding a night candle. Every remaining trace of movement fades softly out of the dark chamber.",
    None, None,
    "Sleeping coals beneath silver ash send mild heat across still boots while vaulted limestone holds calm warmth like cupped hands in darkness.",
    "Alrededor del aro redondo las brasas dormidas brillan solo muy hondo bajo la ceniza. Calor parejo y amable sigue sobre tus botas y rodillas quietas. Las paredes curvas guardan el abrigo como manos cerradas. Todo movimiento termina en el cuarto oscuro.",
    "Bajo un manto de ceniza los carbones dormidos mantienen un calor manso sobre tus pies mientras las paredes curvas guardan el abrigo sin movimiento."
)
add_scene(137,
    "Your upper back rests heavy and completely supported against warm dry stone without any need to adjust posture or shift heels. Every single muscle along neck and shoulders stays soft, warm, and deeply settled. Soft vanilla memory hovers faint inside mild chamber air while roof rain breathes gently overhead. Quiet midnight hours stretch unobstructed toward distant morning.",
    "La noche avanza muy despacio.", "The night moves forward very slowly.",
    "Supported completely by warm dry limestone, loose neck and shoulders rest effortlessly while slow roof rain guides quiet midnight hours onward.",
    "Tu espalda alta descansa pesada y segura contra la roca tibia sin moverse. Cada músculo del cuello y los hombros queda suelto y sereno. Un recuerdo leve de vainilla flota arriba bajo el susurro blando del techo. La noche avanza muy despacio.",
    "Tu espalda reposa pesada contra la piedra tibia sin necesitar cambio alguno mientras el murmullo del techo mece las horas lentas de la noche."
)
add_scene(138,
    "Even the gentle glow along the clay cacao vessel fades entirely now into calm warm twilight beside your hip. Nothing inside the observatory gleams sharply or catches restless sight anymore. Thick ancient masonry holds silent steady warmth across dark plaster floor and bench alike. Resting safely indoors feels natural as roots sleeping deep beneath rainforest earth.",
    None, None,
    "Even faint clay cup gleams dissolve into quiet twilight as thick masonry holds silent warmth like deep roots sleeping under forest earth.",
    "Hasta el brillo débil de la taza de barro se apaga ahora en calma sombra tibia. Ya nada brilla duro ni llama tu vista dormida en el cuarto. Muros antiguos guardan calor fiel por todo el suelo seco. Descansar aquí es tan natural como raíces bajo tierra.",
    "Hasta el último destello sobre el barro se recoge en penumbra cálida mientras la piedra antigua conserva su abrigo como raíces dormidas bajo la selva."
)
add_scene(139,
    "Slow continuous roof rain moves gently across flat stone beams above, sounding softer than wind passing through tall dry grass. Every quiet inhalation merges calmly with that distant natural pulse without dividing thought or counting seconds. Your chest rises lightly once, pauses briefly in soft warmth, and releases into complete ease. Stillness wraps the whole room.",
    None, None,
    "Continuous roof rain above flat stone beams blends calmly with each gentle inhale and long soft release into complete still ease.",
    "La lluvia pareja sobre las piedras altas suena más blanda que el aire en hojas secas. Cada respiro tuyo se mezcla calmo con ese pulso natural sin contar minutos. Tu pecho sube leve una vez y suelta todo peso. La quietud abraza todo el lugar.",
    "La lluvia continua sobre las losas suena más blanda que la brisa y une cada respiro tuyo en una sola quietud que envuelve toda la cámara."
)
add_scene(140,
    "Through heavy peaceful dark, you still recognize the gentle circle of carved stone hearth, dry plaster, warm bench, and quiet star wall nearby. Knowing those faithful shapes surround you without needing to look lets waking watchfulness dissolve completely. Faint lingering cacao sweetness rests silently across calm lips. Deep evening peace keeps steady guard over your rest.",
    "Todo está en silencio adentro.", "Everything is in silence inside.",
    "Warmth and quiet presence of hearth, dry plaster, bench, and star wall let watchfulness dissolve completely inside deep indoor silence.",
    "En la oscuridad dulce sientes cerca la forma fiel del hogar, el banco y la pared. Saber que esos muros secos te cuidan permite soltar ya toda vigilancia. Un gusto suave de cacao queda en calma en tus labios. Todo está en silencio adentro.",
    "En la oscuridad amable sientes la presencia fiel del hogar, el banco y el muro, soltando toda vigilancia mientras adentro reina silencio completo."
)
add_scene(141,
    "Every muscle around your forehead, cheeks, and chin stays entirely smooth beneath warm dim vault air. Forearms rest motionless across your knees with open fingers turned slightly inward in peaceful ease. Out beyond the mountain crest, warm night jungle rests peacefully under cloud and drifting mist. Inside dry limestone shelter, silence stays unbroken and kind.",
    None, None,
    "Smooth brow, slack cheeks, and motionless open hands rest effortlessly inside dry stone shelter while warm jungle valleys sleep under clouds.",
    "Toda tu frente, tus mejillas y tu barbilla quedan lisas en el aire tibio. Tus brazos descansan quietos sobre las rodillas con manos sueltas y suaves. Afuera tras la cima la selva cálida duerme bajo nubes tranquilas. Adentro el silencio sigue amable.",
    "Frente, mejillas y manos quedan del todo serenas en el aire tibio mientras afuera la selva duerme bajo nubes quietas y adentro todo es calma."
)
add_scene(142,
    "From beneath soft white ash in the center circle, dying hardwood coals continue breathing out the last gentle warmth of tonight's hearth. Dry stone plaster holds that mild temperature effortlessly for hours across midnight into dawn. Not a cold breath or harsh note enters anywhere through the thick doorway frame. Comfort settles deep inside resting shoulders.",
    None, None,
    "From beneath pale ash, dying coals breathe lasting mild warmth held steady until dawn inside thick dry limestone vault walls.",
    "Desde abajo de la ceniza blanca las brasas últimas siguen dando calor manso y largo. El estuco seco guarda bien esa tibieza tranquila hasta el amanecer. Ningún frío ni ruido duro entra por el umbral grueso. La calma baja honda en tus hombros.",
    "Desde debajo de la ceniza blanca los últimos carbones exhalan un calor manso que la caliza seca conservará hasta el alba sin ruido ni frío."
)
add_scene(143,
    "Listening lazily without trying to hear any single drop, you allow the gentle hush of hillside rain to carry remaining thoughts outward into night. Nothing waits beside your boots, beside your bench, or along tomorrow's stone stairs. Warm dry shelter holds tonight completely still and unhurried. Both mind and limbs sink softly into deep quietude.",
    "El sueño llega despacio y suave.", "Sleep arrives slowly and gently.",
    "Gentle hillside rain carries final waking thoughts away while warm dry stone shelter cradles relaxed limbs into deep night quietude.",
    "Oyes sin esfuerzo el susurro blando de la lluvia en la loma oscura. Nada espera junto a tus botas ni en la escalera de mañana. El refugio seco guarda esta noche quieta y sin ninguna prisa. El sueño llega despacio y suave.",
    "Escuchas sin esfuerzo el susurro de la lluvia dejando que se lleve cualquier pensamiento mientras el refugio seco acuna tus brazos hacia el sueño suave."
)
add_scene(144,
    "Now the carved star wall, quiet circular coals, and smooth clay vessel rest together inside gentle ember twilight without needing waking sight. Dry corbelled stone holds warm shelter above your resting shoulders through the peaceful hours ahead. Breathing slows almost imperceptibly into soft even rhythm. Every part of tonight's walk rests settled and whole.",
    None, None,
    "Star wall, quiet hearth, and clay cup rest together in ember twilight while dry corbelled limestone shelters your slow breathing.",
    "La pared de estrellas, las brasas quietas y la taza descansan juntas en sombra tibia. La bóveda seca guarda abrigo fiel sobre tus hombros en calma. Tu respiro baja lento hacia un ritmo parejo y blando. Todo tu viaje queda completo en paz.",
    "El muro de estrellas, el hogar quieto y la taza reposan en penumbra cálida mientras la bóveda seca guarda tu respiración lenta y serena."
)

# --- ACT 9 (145..162): Deep night stillness, complete surrender to sleep
add_scene(145,
    "For one fleeting sleepy second, you remember the tiny limestone frog marker beside the ceiba roots and its companion by the upper ridge. No carved trail sign is needed inside this dry inner sanctuary. Here high above wet leaves, the stone wall already holds the quiet night stars toward which those paths led. Resting right here needs nothing more.",
    None, None,
    "A fleeting memory of the small trail frog fades peacefully inside this dry sanctuary where carved stone stars already rest overhead.",
    "Un segundo recuerdas la rana pequeña tallada junto a las raíces del bosque. Ninguna señal hace falta ya aquí dentro del cuarto seco. Arriba en la pared descansan las estrellas hacia donde subía el camino. Quedarse quieto aquí basta del todo.",
    "Recuerdas un instante la rana pequeña tallada junto a las raíces del bosque, sabiendo que el sendero ya culminó bajo este cielo tranquilo."
)
add_scene(146,
    "Soft memories of the black river and mossy bridge linger pleasantly in warm calves while loud water music fades completely away. Inside this vaulted room, only clean warmth and dry silence remain around your low stone seat. Watching one invisible breath drift out slowly into mild dark air leaves your chest lighter. Calm warmth wraps hands and knees.",
    "La rana y el río quedan lejos.", "The frog and the river remain far away.",
    "Gentle memories of river and mossy bridge fade quietly while dry vault stillness and mild warmth wrap relaxed hands and knees.",
    "Recuerdos suaves del río oscuro y el puente quedan ya tranquilos en tus piernas. Adentro solo queda calor limpio y silencio seco junto al asiento bajo. Sueltas un aire largo y calmo en la oscuridad tibio. La rana y el río quedan lejos.",
    "El recuerdo del río y del puente se vuelve lejano y grato mientras solo quedan el calor limpio y el silencio seco alrededor de tu asiento."
)
add_scene(147,
    "Heavy eyelids rest effortlessly shut now without fluttering or seeking dim shapes along the dark ceiling arch. Behind closed lids, soft warmth lingers smoothly like golden dust fading peacefully into night velvet. Ash-veiled hearth embers keep gentle faithful heat beside your boots without making a sound. Everything inside your quiet thoughts settles evenly flat and still.",
    None, None,
    "Heavy eyelids stay calmly shut behind faint golden warmth as ash-veiled embers guard still boots in deep effortless quiet.",
    "Los párpados pesados descansan cerrados ya sin temblor ni búsqueda alguna. Detrás queda solo un calor suave como polvo tibio en noche oscura. Las brasas bajo ceniza guardan abrigo silencioso junto a tus botas quietas. Todo pensamiento queda plano y sereno.",
    "Tus párpados pesados reposan cerrados sin temblor mientras las brasas bajo ceniza guardan un abrigo callado junto a tus pies inmóviles."
)
add_scene(148,
    "Warm earthen shelter around your resting bench feels just as steady and natural as forest soil supporting giant ceiba roots outside. Even through closed eyes, you sense the faithful curved limestone vault arching high above your crown. Distant raindrops glide across roof stones like a soft heavy cotton blanket. Nothing anywhere in dark mountain air wakes your attention.",
    None, None,
    "Vaulted limestone shelter feels steady as deep ceiba roots while roof raindrops pass overhead like a soft quiet cotton blanket.",
    "El refugio seco alrededor del banco se siente firme como raíces bajo tierra. Con los ojos cerrados sientes todavía la bóveda curva arriba en lo alto. Gotas lejanas pasan por el techo como manta blanda de algodón. Nada pide ya tu atención.",
    "Sientes la bóveda firme como raíces profundas mientras la lluvia sobre las losas pasa arriba como una manta suave de algodón."
)
add_scene(149,
    "Releasing the very last trace of posture along your upper back, you let every small shoulder muscle soften completely against dry stone. Jaw, lips, tongue, and brow stay smooth and quiet in warm dark air. Both ankles rest effortlessly heavy inside dry boots beside fading ash. Nothing needs naming, sorting, or remembering inside this silent midnight room.",
    "Tu cuerpo descansa sin esfuerzo.", "Your body rests without effort.",
    "Upper back softens against dry stone and loose jaw and heavy ankles rest completely still with nothing left to sort or remember.",
    "Sueltas del todo cualquier fuerza en la espalda alta contra la piedra seca. Mandíbula, labios y frente quedan lisos en el aire tibio de medianoche. Tus tobillos pesan suaves junto a la ceniza quieta del centro. Tu cuerpo descansa sin esfuerzo.",
    "Sueltas el último esfuerzo de la espalda contra la piedra tibia dejando rostro y pies inmóviles sin nada que recordar."
)
add_scene(150,
    "Deep crimson warmth beneath white ash continues breathing slowly out across dry limestone plaster like a quiet sleeping pulse. Even without looking, your knees sense that steady comforting heat filling the space ahead. Outside down dark valley ridges, tropical rain continues seamlessly across wet fronds and paths. Inside thick ancient stone, calm sleep shelter holds completely true.",
    None, None,
    "Deep ash-covered embers breathe mild warmth across dry knees while tropical rain continues softly down dark jungle ridges outside.",
    "El calor hondo bajo la ceniza respira lento sobre el suelo seco del cuarto. Sin abrir los ojos sientes esa tibieza fiel frente a tus rodillas. Afuera por las lomas oscuras sigue la lluvia tibia en silencio. Adentro el refugio guarda todo seguro.",
    "El calor hondo bajo la ceniza respira lento frente a tus rodillas mientras afuera la lluvia sigue cayendo en silencio sobre las lomas oscuras."
)
add_scene(151,
    "Hands lie completely open and heavy across your relaxed lap after tonight's peaceful climb from forest floor to ridge summit. Finger by finger, every tiny trace of waking tension drains smoothly away into warm quiet air. High overhead, distant roof showers slow into soft velvety stillness. Breathing glides in and out silently without waking control.",
    None, None,
    "Heavy open hands rest on your lap as every trace of waking grip drains away beneath soft velvety roof rain.",
    "Tus manos quedan del todo abiertas y pesadas sobre tu regazo tranquilo. Dedo por dedo sale todo resto de fuerza hacia el aire tibio. Muy arriba la lluvia del techo suena como silencio blando. El aire entra y sale sin control alguno.",
    "Tus manos abiertas reposan pesadas mientras sale hasta la última tensión y la respiración fluye sola bajo el susurro blando del techo."
)
add_scene(152,
    "Completely still evening air inside the stone sanctuary carries scarcely a whisper of sweet vanilla cacao and clean dry timber. No stray chill touches your collar and no spark brightens behind closed eyelids. Your whole weight rests securely against ancient carved limestone, grounded and warm. Stillness older than tall rainforest trees surrounds your peaceful rest completely.",
    "El aire es suave y el cuarto está calmo.", "The air is gentle and the room is calm.",
    "Still vault air holds a faint whisper of cacao and dry stone while grounded warmth older than rainforest trees holds your rest.",
    "El aire quieto del cuarto guarda apenas un recuerdo dulce de cacao y roca seca. Ningún frío toca tu cuello ni molesta tus ojos cerrados. Todo tu peso descansa seguro contra la piedra antigua. El aire es suave y el cuarto está calmo.",
    "El aire quieto guarda un recuerdo tenue de cacao y roca seca mientras tu cuerpo reposa seguro en una quietud más antigua que los árboles."
)
add_scene(153,
    "Far beyond the silent doorway threshold, jungle rain fades into one unbroken velvet hum blending trees, roof stone, and sleeping coals together. Listening lazily without concentrating, you hear no sharp note anywhere inside the dark valley night. Each gentle exhale lengthens slightly into effortless stillness. Every step of tonight's mountain journey has delivered you peacefully home.",
    None, None,
    "Distant jungle rain blends trees, roof stone, and sleeping coals into one soft velvet hum as slow exhales drift deeper toward sleep.",
    "Más allá de la puerta callada la lluvia junta árboles, techo y brasas dormidas. Todo forma un solo sonido blando sin ninguna nota dura en la noche. Cada salida de aire se alarga suave hacia un reposo profundo. Todo el camino te trajo ya a casa.",
    "Más allá del umbral callado la lluvia une selva, techo y brasas dormidas en un solo murmullo blando al final de tu viaje."
)
add_scene(154,
    "Opening heavy eyelids scarcely a slit one final quiet time, you see the pale star wall resting unchanged inside soft dark shadow. Every muscle across knees, back, and hands feels deeply settled against warm stone. That calm carved sky waits patiently without needing light or eyes to stay whole. Inside this sanctuary, time flows gentler than rain.",
    None, None,
    "Scarcely opening heavy lids once more, you see the star wall resting unchanged in soft dusk while time flows gentler than rain.",
    "Abres apenas los párpados pesados una última vez hacia el cuarto oscuro. La pared de estrellas descansa igual dentro de una sombra muy blanda. Cada músculo de espalda y manos pesa cómodo en la piedra tibia. El tiempo corre más suave que la lluvia.",
    "Entreabres un instante los párpados viendo intacta la pared de estrellas en penumbra mientras el tiempo corre más lento que la lluvia."
)
add_scene(155,
    "Even without lifting an arm, you know the simple fired clay vessel waits safely beside your resting seat along the smooth bench stone. Both palms rest completely loose and warm upon your knees while eyes drift shut again. Mild radiant heat lingers gently from fading hardwood ash. Across dark limestone, carved night constellations keep silent watch above.",
    "La taza descansa al lado en paz.", "The cup rests beside in peace.",
    "Knowing the clay bowl sits safely nearby, you let warm palms stay loose as eyes close gently beneath silent carved stone stars.",
    "Sin mover un brazo sabes que el cuenco liso espera firme junto a ti. Tus palmas siguen sueltas y tibias mientras los ojos vuelven a cerrarse. Un resto suave de calor viene todavía de la ceniza blanca. La taza descansa al lado en paz.",
    "Sin mover el brazo sabes que la taza espera firme a tu lado mientras tus palmas siguen tibias y los ojos vuelven a cerrarse bajo las estrellas talladas."
)
add_scene(156,
    "Every calm stage of tonight's walk rests settled harmoniously together inside dry mountain stone. Raised white causeway, towering ceiba, black river, stone stairs, warm cacao, and star wall stay calmly complete inside your body. None of them ask you to trace or repeat their names anymore. Low embers hold steady comfort while your breath flows slow.",
    None, None,
    "Causeway, ceiba, dark river, stairs, cacao, and star wall settle peacefully inside relaxed body stillness beside low faithful embers.",
    "Cada tramo de la noche descansa unido en paz dentro de la piedra seca. Calzada blanca, ceiba alta, río oscuro, escalera, cacao y estrellas quedan completos. Ninguno pide ya que repitas su nombre ahora. Las brasas bajas guardan calor quieto.",
    "Calzada blanca, ceiba, río oscuro, escalera, cacao y estrellas descansan juntos en tu cuerpo quieto junto a las brasas fieles."
)
add_scene(157,
    "Steady warm rain tapping faintly across high limestone roof slabs creates a slow natural rhythm made quietly for deep night rest. Behind your shoulder, thick carved stone shields your quiet corner completely from valley mist. Staying right here in mild dry shelter until soft dawn feels effortless. Outside across dark hills, rainforest water continues gently without needing your watch.",
    None, None,
    "Roof rain keeps a slow natural rhythm over dry stone walls shielding your rest until dawn while dark jungle hills drink calmly outside.",
    "La lluvia tibia sobre las losas altas marca un ritmo lento hecho para dormir. Detrás de tu hombro la piedra gruesa protege tu rincón de toda niebla. Quedarte aquí seguro hasta el alba resulta fácil y grato. Afuera la selva sigue tranquila sin ti.",
    "La lluvia sobre las losas altas sostiene un ritmo lento hecho para el sueño mientras la piedra gruesa te resguarda hasta el alba."
)
add_scene(158,
    "Smooth warm limestone beneath your back and legs keeps steady gentle support through the quietest hours before daylight arrives. Nothing inside this vaulted chamber alters quickly or surprises sleeping senses in darkness. Clay bowl sits peacefully beside ash-covered coals along dry floor stone. Letting go completely feels as soft and natural as rainwater sinking into moss.",
    "La piedra guarda calor hasta el alba.", "The stone keeps warmth until dawn.",
    "Warm limestone supports your still posture steadily beside ash-covered coals and clay cup as letting go feels natural as rain in moss.",
    "La piedra lisa debajo de tu cuerpo sostiene firme tu reposo en estas horas hondas. Nada cambia de golpe dentro de la bóveda oscura y segura. La taza sigue quieta junto a la ceniza blanca. La piedra guarda calor hasta el alba.",
    "La caliza tibia sostiene firme tu reposo durante las horas hondas junto al cuenco quieto y la ceniza blanca hasta el amanecer."
)
add_scene(159,
    "Behind softly closed eyelids, faint lingering amber warmth melts smoothly into deep velvet dark free of shape, effort, or waking thought. You scarcely distinguish distant roof rain from quiet valley mist whispering far down the mountain slope. Both inside and outside the ancient observatory feel equally kind, calm, and slow. Your chest rises lightly once, then settles deeper.",
    None, None,
    "Behind closed lids, lingering warmth melts into velvet dark as distant rain whispers peacefully and chest settles deeper into calm stillness.",
    "Detrás de tus párpados cerrados el último calor se funde en terciopelo oscuro. Apenas notas si la lluvia suena arriba en el techo o abajo en la loma. Dentro y fuera del observatorio todo parece igual de amable. Tu pecho sube leve y baja hondo.",
    "Tras tus párpados cerrados el último calor se vuelve terciopelo oscuro y tu pecho sube apenas para descender más hondo en quietud."
)
add_scene(160,
    "One final faint warmth lingers softly around the circular stone hearth as fine ash finishes settling cleanly over sleeping hardwood coals. Mild dry air stays comfortable across open palms, relaxed wrists, and smooth forehead alike. Across vast dark Maya hills, warm rainforest showers keep patient watch until gentle sunrise. Nothing inside this calm night asks you to wake.",
    None, None,
    "Final ash-tucked warmth lingers across open palms and smooth brow while warm Maya rainforests keep patient watch until morning sunrise.",
    "Un último abrigo suave queda en torno al aro redondo bajo la ceniza ya dormida. El aire tibio descansa amable sobre tus manos abiertas y tu frente lisa. Por las colinas oscuras la lluvia cuida la noche hasta el sol. Nada te pide despertar.",
    "Un último calor amable rodea el aro bajo la ceniza dormida mientras la lluvia vela las colinas oscuras sin pedirte jamás despertar."
)
add_scene(161,
    "Eyelids rest deeply relaxed against warm cheeks now while quiet star grooves linger behind sight like faint comforting threads of calm night. Subtle roasted cacao, dry limestone, and ember heat blend into one slow, unbroken peace around your body. Having carried you smoothly above the rainforest canopy, this ancient stone sanctuary keeps your night safe in stillness.",
    None, None,
    "Relaxed lids rest warm while cacao, dry limestone, and ember heat blend into unbroken peace holding your body safely above the forest.",
    "Tus párpados descansan pesados contra tus mejillas calmas en total quietud. El olor tenue de cacao, piedra seca y brasas se une en una sola paz. Tras guiarte sobre las copas verdes, la bóveda antigua guarda tu sueño seguro. Todo descansa en silencio.",
    "Tus párpados reposan pesados en quietud total mientras cacao, caliza seca y brasas forman una sola paz sobre el bosque dormido."
)
add_scene(162,
    "Deep, unhurried night begins peacefully right here inside dry mountain stone with the clay cup beside your hand and carved stars overhead. Outside thick corbelled walls, the living Maya jungle holds its warm rain gently among broad leaves. Inside beside low sleeping embers, warm rock keeps your shoulders cozy and still. Every high step rests behind you now.",
    "La noche es buena. El bosque guarda la lluvia.", "The night is good. The forest keeps the rain.",
    "Deep peaceful night settles inside dry mountain stone beside the clay cup and carved stars while the living jungle keeps its rain.",
    "Empieza en paz la noche honda dentro del refugio seco con tu taza al lado. Afuera de los muros gruesos la selva viva guarda la lluvia tibia entre hojas. Adentro la piedra abriga tus hombros quietos. La noche es buena y el bosque guarda la lluvia.",
    "Comienza en paz la noche profunda dentro de la piedra seca con la taza cerca y las estrellas arriba mientras la selva viva guarda la lluvia tibia."
)

assert len(SCENES) == 162, f"Expected 162 scenes, got {len(SCENES)}"

def render_subimage_script(sid):
    id_str, whole_num, keep, cam, add, where = SUBIMAGES[sid]
    return [
        f"[IMAGE|{id_str}] From {whole_num:02d}",
        f"KEEP: {keep}",
        f"CAMERA: {cam}",
        f"ADD: {add}",
        f"WHERE: {where}",
    ]

def validate():
    errors = []
    # Check word counts & sentences & punctuation
    for sid, en_act, es_act, en_tr, en_rec, es_rec, es_plot in SCENES:
        wc_act = len(en_act.split())
        s_act = [x for x in re.split(r'[.!?]+', en_act) if x.strip()]
        if not (55 <= wc_act <= 70):
            errors.append(f"ACT {sid:03d} EN wc={wc_act} (need 55-70)")
        if not (4 <= len(s_act) <= 5):
            errors.append(f"ACT {sid:03d} EN sents={len(s_act)} (need 4-5)")
        for field_name, txt in [("en_act", en_act), ("es_act", es_act or ""), ("en_tr", en_tr or ""), ("en_rec", en_rec), ("es_rec", es_rec), ("es_plot", es_plot)]:
            if ":" in txt or ";" in txt:
                errors.append(f"{sid:03d} {field_name} has colon/semicolon")
            if "?" in txt:
                errors.append(f"{sid:03d} {field_name} has question mark")
        if "suddenly" in en_act.lower():
            errors.append(f"{sid:03d} en_act has suddenly")
        # Recall EN 25-35 words, 2-3 sents
        wc_er = len(en_rec.split())
        s_er = [x for x in re.split(r'[.!?]+', en_rec) if x.strip()]
        if not (20 <= wc_er <= 38) or not (2 <= len(s_er) <= 3):
            errors.append(f"RECALL {sid+162:03d} EN wc={wc_er}, sents={len(s_er)}")
        # Recall ES 25-40 words, 4-5 sents
        wc_sr = len(es_rec.split())
        s_sr = [x for x in re.split(r'[.!?]+', es_rec) if x.strip()]
        if not (25 <= wc_sr <= 40) or not (4 <= len(s_sr) <= 5):
            errors.append(f"RECALL {sid+162:03d} ES wc={wc_sr}, sents={len(s_sr)} -> {es_rec}")
        # Spanish checks
        for lbl, stxt in [("es_act", es_act or ""), ("es_rec", es_rec), ("es_plot", es_plot)]:
            if re.search(r'\bfuera\b', stxt, re.I):
                errors.append(f"{sid:03d} {lbl} uses fuera: {stxt}")
            if re.search(r'\btoda el agua\b', stxt, re.I):
                errors.append(f"{sid:03d} {lbl} uses toda el agua")
            if len(re.findall(r'\btú\b', stxt.lower())) > 1:
                errors.append(f"{sid:03d} {lbl} has >1 tú")
            if re.search(r'\b(?:como si|para que|antes de que|sin que)\b', stxt, re.I):
                errors.append(f"{sid:03d} {lbl} has subj conj")
    # Brief words check
    brief_words = ["lluvia", "camino", "árbol", "noche", "piedra", "agua", "bosque", "fuego", "calor", "taza", "barro", "estrella", "luz", "puerta", "casa", "suelo", "pared", "dulce", "cacao", "tranquilo", "suave"]
    act_es_all = " ".join((x[2] or "").lower() for x in SCENES)
    missing_brief = [w for w in brief_words if not re.search(rf'\b{re.escape(w)}s?\b', act_es_all)]
    if missing_brief:
        errors.append(f"Missing brief words in ACT_1-9 TARGET_es: {missing_brief}")
    return errors

errs = validate()
if errs:
    print("VALIDATION ISSUES:", len(errs))
    for e in errs:
        print(" ", e)
else:
    print("VALIDATION CLEAN!")

# Write visual_prompts.md
vp_out = []
for wnum, wdesc in WHOLE_PROMPTS:
    vp_out.append(f"PROMPT: {wdesc}, 16:9, no text")
    subs = [(sid, v) for sid, v in SUBIMAGES.items() if v[1] == wnum]
    for _, (id_str, _, keep, cam, add, where) in sorted(subs):
        vp_out.append(f"SUBIMAGE {id_str}: From {wnum:02d}")
        vp_out.append(f"KEEP: {keep}")
        vp_out.append(f"CAMERA: {cam}")
        vp_out.append(f"ADD: {add}")
        vp_out.append(f"WHERE: {where}")
(EP_DIR / "visual_prompts.md").write_text("\n".join(vp_out) + "\n", encoding="utf-8")

# Write script.md
out = [
    "# EPISODE: EP01_maya_jungle_rain",
    "# TARGET_LANG: es",
    "# NATIVE_LANG: en",
    "# BRIEF: Тёплый ночной дождь в джунглях майя: поднятая известняковая дорога сакбе с силуэтом храмового служителя у курильницы копала, дерево сейба и резная лягушка без железных инструментов, низкий каменный мост, подъём по сухой кладке без раствора к обсерватории со ступенчатой ложной аркой, тёплое какао и внутренний звёздный календарь. Слова: lluvia, camino, árbol, noche, piedra, agua, bosque, fuego, calor, taza, barro, estrella, luz, puerta, casa, suelo, pared, dulce, cacao, tranquilo, suave.",
    "# Оценка хронометража: акты ~95–110 мин, всего речь ~330–360 мин. Остаток до 600 мин — тихий фон на сборке.",
    "",
]

# Pass 1: ACT_1..ACT_9
for act_idx in range(9):
    act_num = act_idx + 1
    out.append(f"## BLOCK: {ACT_NAMES[act_idx]}")
    if act_num == 1:
        out.extend([
            "[000|NARRATOR_NATIVE_en|0.88] Let the weight of the day slip smoothly off your shoulders, and let both hands rest loose and open at your sides. Unclench your jaw and allow your breathing to fall into an easy, natural pace. Whatever needed your attention earlier has already closed for the evening. Nothing out here asks for hurry, effort, or waking thought tonight.",
            "[PAUSE|1.5]",
            "[000|NARRATOR_NATIVE_en_scene|0.88] Warm night rain settles gently across a Classic Maya jungle along a raised white limestone road built without iron tools toward an ancient ridge observatory. Fitted completely dry without mortar under a stepped stone vault, that sanctuary keeps an indoor carved star map aligned to three-hundred-sixty-five-day sun cycles and two-hundred-sixty-day sacred calendars for cloudy monsoon nights.",
            "[PAUSE|1.5]",
            "[000|NARRATOR_NATIVE_en_lantern|0.88] Most of this journey unfolds calmly in English, guiding you unhurriedly along the mossy limestone path up toward shelter. Every now and then, a brief Spanish phrase enters slowly and quietly, followed right away by its plain English translation. There is no lesson waiting here and nothing to memorize, so simply listen and drift comfortably toward rest.",
            "[PAUSE|1.5]",
        ])
    native_speed = "0.85" if act_num <= 3 else ("0.82" if act_num <= 6 else "0.80")
    target_speed = "0.78" if act_num <= 3 else "0.75"
    end_pause = "[PAUSE|2.0]" if act_num >= 7 else "[PAUSE|1.5]"

    s_start = act_idx * 18 + 1
    s_end = s_start + 18
    for sid, en_act, es_act, en_tr, _, _, _ in SCENES[s_start - 1 : s_end - 1]:
        if sid in WHOLE_AT_SCENE:
            wnum = WHOLE_AT_SCENE[sid]
            out.append(f"[IMAGE|{wnum:02d}] {WHOLE_PROMPTS[wnum - 1][1]}")
        if sid in SUBIMAGES:
            out.extend(render_subimage_script(sid))
        out.append(f"[{sid:03d}|NARRATOR_NATIVE_en|{native_speed}] {en_act}")
        out.append("[PAUSE|1.5]")
        if es_act is not None:
            out.append(f"[{sid:03d}|NARRATOR_TARGET_es|{target_speed}] {es_act}")
            out.append("[PAUSE|1.5]")
            out.append(f"[{sid:03d}|NARRATOR_NATIVE_en_translate|{native_speed}] {en_tr}")
            out.append(end_pause)
    out.append("")

# Pass 2: RECALL_1..RECALL_3
for blk_idx in range(3):
    out.append(f"## BLOCK: RECALL_{blk_idx + 1}")
    s_start = blk_idx * 54 + 1
    s_end = s_start + 54
    for sid, _, _, _, en_rec, es_rec, _ in SCENES[s_start - 1 : s_end - 1]:
        if sid in WHOLE_AT_SCENE:
            wnum = WHOLE_AT_SCENE[sid]
            out.append(f"[IMAGE|{wnum:02d}] {WHOLE_PROMPTS[wnum - 1][1]}")
        if sid in SUBIMAGES:
            out.extend(render_subimage_script(sid))
        rid = sid + 162
        out.append(f"[{rid:03d}|NARRATOR_NATIVE_en|0.80] {en_rec}")
        out.append("[PAUSE|2.0]")
        out.append(f"[{rid:03d}|NARRATOR_TARGET_es|0.75] {es_rec}")
        out.append("[PAUSE|2.0]")
        out.append(f"[{rid:03d}|NARRATOR_TARGET_es_repeat|0.70] {es_rec}")
        out.append("[PAUSE|4.0]")
    out.append("")

# Pass 3: PLOT_TARGET_1..PLOT_TARGET_3
for blk_idx in range(3):
    out.append(f"## BLOCK: PLOT_TARGET_{blk_idx + 1}")
    s_start = blk_idx * 54 + 1
    s_end = s_start + 54
    for sid, _, _, _, _, _, es_plot in SCENES[s_start - 1 : s_end - 1]:
        if sid in WHOLE_AT_SCENE:
            wnum = WHOLE_AT_SCENE[sid]
            out.append(f"[IMAGE|{wnum:02d}] {WHOLE_PROMPTS[wnum - 1][1]}")
        if sid in SUBIMAGES:
            out.extend(render_subimage_script(sid))
        pid = sid + 324
        out.append(f"[{pid:03d}|NARRATOR_TARGET_es|0.75] {es_plot}")
        out.append("[PAUSE|2.5]")
    out.append("")

out.extend([
    "## PLAYLIST_SEQUENCE",
    "PLAY: ACT_1_SACBE_AND_BRIDGE, ACT_2_OBSERVATORY_CLIMB, ACT_3_THRESHOLD_AND_VAULT (mode=full, repeat=1)",
    "PLAY: ACT_4_HEARTH_AND_CACAO, ACT_5_CARVED_STAR_WALL, ACT_6_CELESTIAL_STONE_MAP (mode=full, repeat=1)",
    "PLAY: ACT_7_BENCH_AND_EMBERS, ACT_8_DEEP_VAULT_QUIET, ACT_9_DEEP_NIGHT_STILLNESS (mode=full, repeat=1)",
    "PLAY: RECALL_1, RECALL_2, RECALL_3 (mode=full, repeat=1)",
    "PLAY: PLOT_TARGET_1, PLOT_TARGET_2, PLOT_TARGET_3 (mode=full, speed_mult=0.82, repeat=1)",
])

(EP_DIR / "script.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("Wrote visual_prompts.md and script.md cleanly!")
PY
