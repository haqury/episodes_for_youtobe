#!/usr/bin/env python3
"""Apply remaining exact handcrafted RECALL/word-count fixes to alexandria_part1.py and alexandria_part2.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alexandria_part1 import HOOK_000, SCENES_1_54
from alexandria_part2 import SCENES_55_108
from fix_alexandria import format_part_py

PATCHES = {
    1: {
        "rec_en": "You cross pale limestone flagstones in Ptolemaic Alexandria beneath gentle Mediterranean night rain today. Glowing stone portico eaves wait calmly ahead through warm coastal sea air.",
    },
    13: {
        "rec_es": "Entras al gran salón rodeado de nichos de cedro. Soportes altos de bronce sostienen lámparas de aceite dorado. Las losas de piedra reflejan la luz del cuarto. La lluvia afuera suena como un murmullo lejano.",
    },
    15: {
        "rec_es": "A la derecha junto a un soporte de bronce reposa un escriba de espaldas. Viste túnica blanca de lino y guarda su pluma. Sale despacio por un arco en silencio. Deja su lámpara tibia encendida.",
    },
    18: {
        "rec_es": "Desde el centro sientes el ritmo quieto de toda la noche. Afuera la lluvia sigue cayendo sobre las losas de la ciudad. Adentro las lámparas cuidan cientos de miles de rollos. Avanzas hacia la galería.",
    },
    27: {
        "rec_es": "Te sientas un momento en un banco de cedro con lino crema. La tela de Egipto refresca tus piernas sin humedad ni peso. Al lado espera un atril con ranuras para rollos. El silencio crece aquí.",
    },
    28: {
        "rec_es": "En la esquina del patio cae agua desde barro rojo. Riega hojas de loto enano y helechos bajo luz ámbar. Olores de musgo y menta entran despacio por el aire. Naturaleza y piedra descansan en paz.",
    },
    31: {
        "rec_es": "En el estudio ves hojas lisas de papiro sobre cedro firme. Al lado descansan plumas de caña, pastillas de tinta y anillos de bronce. Lámparas de barro iluminan el metal con tono ámbar. Todo guarda orden.",
    },
    32: {
        "rec_es": "Miras de cerca una hoja crema con fibras cruzadas de papiro. Artesanos prensan tiras húmedas de tallo verde sobre piedra plana. La savia natural une todo como hoja firme al sol. Queda como seda seca.",
    },
    33: {
        "rec_es": "Plumas de caña descansan junto a platos con pastillas de tinta negra. Los escribas mezclan humo de pino, agua y goma de acacia. La tinta seca rápido y deja letras claras. Todo muestra oficio antiguo.",
    },
    41: {
        "rec_es": "Tras puertas caladas de cedro reposan rollos atados con seda. Sellos redondos de barro cocido cuidan las copias del museo. La luz amarilla cruza cuadros de madera sobre la piedra. Todo duerme en cada estante.",
    },
    54: {
        "rec_es": "Cruzas tres pasos de piedra hacia la luz cálida del estudio. Afuera sigue la lluvia como cortina plateada entre columnas de mármol. Detrás duerme segura la biblioteca bajo cedro firme. Quedas listo para sentarte.",
    },
    55: {
        "rec_es": "Bajas con calma al lecho de cedro con cojines de lino. Paredes de madera guardan calor grato alrededor de tu espalda. Tres pasos allá separan columnas el suelo seco. Tu columna se relaja en paz.",
    },
    58: {
        "rec_es": "Tomas entre ambas manos la taza de barro rojo junto al borde. La lámpara de alabastro baña el barro en tono de miel. Sube olor grato de manzanilla desde el agua caliente. Tus dedos entran en calor.",
    },
    66: {
        "rec_en": "Overhead inside painted ceiling coffers, muted gold rosettes rest quietly inside deep indigo plaster squares. Mellow bronze flame light washes those corners gently while worries drift effortlessly away.",
    },
    73: {
        "rec_es": "Junto a la mesa baja de cedro arden más bajas dos llamas. Su brillo toca el barro de la taza y las columnas. Afuera siguen hilos de lluvia bajo nubes de noche. Sombras tibias llegan calmas.",
    },
    75: {
        "rec_en": "Soft rain against the courtyard mosaic pool feels gentle as brushed wool. Calm harbor winds rest completely still across empty, quiet, rinsed Alexandria streets outside.",
    },
    76: {
        "rec_en": "Tucking one relaxed hand beneath soft flax folds brings deep peaceful calm. Steady warmth moves along resting fingertips with zero need to open scrolls tonight.",
    },
    79: {
        "rec_es": "Afuera entre columnas cae el agua en hilos sueltos y lentos. Cada gota suena clara una vez sobre el estanque antes de callar. El aire huele a mar y ciprés verde. Respiras hondo y fácil.",
    },
    81: {
        "rec_es": "Detrás de tu hombro descansan medio millón de rollos en sus estantes. Ninguna pieza rueda ni cae dentro de la biblioteca silenciosa. Desde el puerto hasta el techo reina reposo constante. Perteneces a esta calma.",
    },
    83: {
        "rec_es": "Gotas sueltas caen con largas pausas desde los aleros del patio. El agua suena más lejos sobre mármol negro quieto. Adentro brilla el alabastro como brasa en la noche. Toda la sala guarda silencio.",
    },
    91: {
        "rec_en": "In the cedar-lined corner niche, one lone alabaster lamp glows calmly beside closed linen-sleeved scrolls. Wet outer portico pavement catches crisp emerging Mediterranean stars overhead.",
    },
    92: {
        "rec_en": "Both harbor watchman and quiet linen-robed scribe sleep safely inside dark Alexandria tonight. Anchored harbor merchant ships rock barely noticeably beneath emerging clear stars overhead.",
    },
    93: {
        "rec_en": "Steady linen warmth soothes tired calves and knees smoothly tonight. Faint translucent alabaster glows scarcely brighter than soft moonlight over cedar tables and high beams.",
    },
    95: {
        "rec_en": "Carved translucent calcite glows deep warm orange around a quiet noiseless flame. Dried bay scent and coastal calm linger faintly behind peaceful closed eyelids tonight.",
    },
    97: {
        "rec_en": "Rare final roof droplets tap distant courtyard water between long peaceful silences tonight. Cozy wool keeps toes and fingertips evenly warm against cool midnight air.",
    },
    98: {
        "rec_en": "Effortless closed eyelids, slack cheeks, and a resting tongue feel completely light tonight. Neck weight surrenders smoothly into plump reed-stuffed flax bolsters inside stone stillness.",
    },
    100: {
        "rec_es": "Calor amable baja desde el pecho por brazos sueltos hasta los pies. Ninguna inquietud queda en espalda, tobillos ni rodillas en lino. Los sonidos de lluvia quedan olvidados en la memoria. El silencio llena todo.",
    },
    104: {
        "rec_en": "Warm silence shelters five hundred thousand wrapped papyrus scrolls from ship copies to botanical drawings. Thick limestone keeps every empty hall and slumbering shelf secure.",
    },
    105: {
        "rec_en": "Attention dissolves smoothly away from tired limbs toward pure wordless warmth tonight. Natural slow breathing glides beneath faint honey ceiling glow gently wrapping sleeping Alexandria.",
    },
    106: {
        "rec_en": "Half-dreamed images of coastal pines, wooden pens, and harbor ripples melt inside stone calm. Pure starlight gleams flat across silent black mosaic courtyard water outdoors.",
    },
}

def apply_patches(scenes):
    out = []
    for sid, act_en, tgt_es, tr_en, rec_en, rec_es, plot_es in scenes:
        p = PATCHES.get(sid, {})
        out.append((
            sid,
            p.get("act_en", act_en),
            p.get("tgt_es", tgt_es),
            p.get("tr_en", tr_en),
            p.get("rec_en", rec_en),
            p.get("rec_es", rec_es),
            p.get("plot_es", plot_es),
        ))
    return out

if __name__ == "__main__":
    p1 = apply_patches(SCENES_1_54)
    p2 = apply_patches(SCENES_55_108)
    Path("tmp/alexandria_part1.py").write_text(
        format_part_py("SCENES_1_54", "# Scenes 000..054 (ACT_1..ACT_3 + matching RECALL_1 + PLOT_TARGET_1)", p1, hook=HOOK_000),
        encoding="utf-8",
    )
    Path("tmp/alexandria_part2.py").write_text(
        format_part_py("SCENES_55_108", "# Scenes 055..108 (ACT_4..ACT_6 + matching RECALL_2 + PLOT_TARGET_2)", p2),
        encoding="utf-8",
    )
    print("Applied remaining patches cleanly.")
