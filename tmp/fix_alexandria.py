#!/usr/bin/env python3
"""Apply hand-crafted fixes and clean clause-splits to alexandria_part1.py & alexandria_part2.py, then run QA."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from alexandria_part1 import HOOK_000, SCENES_1_54
from alexandria_part2 import SCENES_55_108

def sents(t): return [s.strip() for s in re.split(r"[.!?]+", t) if s.strip()]
def words(t): return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ'-]+", t)

# Exact handcrafted overrides for ACT_EN, REC_EN, REC_ES, PLOT_ES where grammar, tense, sentence-count, or length needs explicit rewriting
EXACT_FIXES = {
    1: {
        "rec_en": "You cross pale limestone flagstones in Ptolemaic Alexandria beneath gentle Mediterranean night rain. Glowing stone portico eaves wait calmly ahead through warm sea air.",
    },
    8: {
        "act_en": "Pausing beside a wide cedar receiving chest resting on low bronze feet, you notice two freshly copied papyrus rolls resting atop its dry plank lid. By royal Alexandrian decree under Ptolemaic kings, port inspectors boarded every incoming vessel at the Great Harbor. Clerks copied manuscripts onto clean Nile papyrus cleanly. Treasured originals stayed here as books from the ships, while captains sailed onward with crisp copies.",
    },
    9: {
        "act_en": "Leaning near the dry cedar chest, you notice each cream papyrus roll sleeps safely tucked inside an unbleached linen sleeve against dust and dampness. A slender cedarwood tag called a sillybos dangles quietly from its linen cord. Neat red-ink author titles let scribes identify scrolls without unrolling delicate fibers. Thoughtful order keeps five hundred thousand fragile works calm across decades.",
    },
    12: {
        "plot_es": "Alzas la vista sobre la columnata pintada y sigues vigas gruesas de ciprés y cedro que sostienen tramos profundos en sombra. Maestros antiguos impregnan cada viga con aceite amargo de cedro contra humedad marina e insectos. La luz tibia sube por casetones tallados. Delante abren puertas altas hacia el salón de rollos.",
    },
    15: {
        "act_en": "Down the right reading aisle beside a tall bronze stand, a mild Alexandrian scribe in clean white linen sits seen softly from behind. Before a low wooden lectern, he slips his thin reed calamus pen neatly inside a brass case. Rising without sound, he walks gently out through a far arched doorway. Leaving his warm reading lamp keeps the hall friendly.",
    },
    16: {
        "act_en": "Walking calmly past three wide bays of smooth cedar shelving, you feel clean salt-free warmth maintained carefully by thick hollow stone outer walls. High beneath open clerestory wooden louvers, faint draft vents carry excess humid night air upward before dampness settles on reeds. Silent architectural foresight guards fragile thoughts cleanly in darkness. Nothing whirrs or smokes inside peaceful bays.",
    },
    20: {
        "act_en": "Stopping beside a waist-high alcove rack, you look calmly at wooden index chests preserving Callimachus's landmark catalog called the Pinakes across one hundred twenty neat scrolls. Working quietly here, the poet-scholar from Cyrene sorted Greece's entire written memory systematically. Each roll records topic, author biography, opening line, and total line count. Human knowledge rests arranged like calm stars across cedar shelves.",
        "plot_es": "Te detienes junto a un estante bajo y miras cajas de madera que guardan el famoso catálogo Pinakes de Calímaco en ciento veinte rollos. Aquí ordena el poeta y sabio de Cirene toda la memoria escrita por tema, vida del autor y primeras líneas. Cada obra conserva un sitio exacto. El saber reposa como estrellas limpias.",
    },
    23: {
        "plot_es": "Pasas sin ruido doce tramos de cedro numerado y respiras aceite dulce de bálsamo junto con papiro seco y pino de costa. La lluvia más allá de las columnas vuelve cada rincón silencio blando como algodón. Cortinas ligeras de lino se recogen atadas junto a pasos abiertos. Ninguna puerta fría cierra el paso.",
    },
    31: {
        "plot_es": "Dentro de este rincón de estudio brilla una mesa pesada de cedro con hojas prensadas de papiro crema. Al lado reposan plumas de caña, pastillas secas de tinta y anillos limpios de bronce celeste. Lámparas bajas de barro bañan metal y papel en luz ámbar tibia. Ciencia griega y oficio egipcio conviven en calma.",
    },
    32: {
        "act_en": "Bending calmly closer over an unrolled cream sheet beside brass weights, you inspect how Nile craftsmen made light durable paper from marsh stalks. Artisans lay thin vertical pith strips tightly side by side and place horizontal strips across them. Heavy flat stones press both wet layers smoothly together. Natural plant sap bonds every pale sheet silk-smooth under dry sunshine.",
        "rec_en": "Closer over an unrolled cream sheet, you inspect twin perpendicular pith layers pressed from Nile marsh reeds. Natural plant sap bonds both dry layers silk-smooth under sunlight.",
        "plot_es": "Te inclinas cerca de una hoja abierta junto a pesas de bronce y ves cómo artesanos del Nilo hacen papel duradero con tallos altos de papiro. Colocan tiras finas en cruz sobre piedras planas. Prensan ambas capas húmedas con calma al sol. La savia natural une fibras hasta quedar suaves como seda.",
    },
    33: {
        "plot_es": "Junto a la hoja lisa descansan plumas afiladas de caña del río junto a platos de barro con pastillas secas de tinta negra. Los escribas muelen hollín de pino con agua limpia y goma suave de acacia. La tinta seca rápido sobre fibra crema. Cada trazo resulta nítido y calmo.",
    },
    35: {
        "rec_es": "Los aros de bronce de Eratóstenes reposan quietos junto a la tinta. Con sombras de solsticio mide el tamaño de la Tierra. Hoy sus círculos grabados brillan bajo la llama tibia. Las grandes ideas descansan en paz.",
        "plot_es": "Alzas la vista hacia la esfera armilar de bronce junto a platos de tinta y ves anillos graduados usados aquí por Eratóstenes. Este astrónomo compara sombras del solsticio entre pozos de Siena y obeliscos de Alejandría para medir la Tierra con acierto. Esta noche los aros descansan quietos. El metal brilla dulce.",
    },
    39: {
        "act_en": "Running one relaxed palm along the polished cypress balustrade rail, you feel seasoned wood hold gentle daytime heat against nocturnal damp. Alexandrian shipwrights and carpenters fit wide cedar balcony deck planks cleanly together. Interlocking wooden tongue seams hold tight without iron spikes that rust near sea wind. Your bare sandals pad noiselessly along smooth reed floor matting.",
        "plot_es": "Pasas una palma por la baranda pulida de ciprés y notas cómo la madera curada conserva calor amable frente al aire nocturno. Carpinteros encajan tablas anchas con ensambles de madera sin clavos de hierro. Esteras finas apagan tus pisadas. Todo el piso alto queda silencioso.",
    },
    40: {
        "act_en": "Stopping calmly halfway down the upper gallery, you gaze across low open timber bays stacked with Alexandrian editions of Homer's Iliad and Odyssey. Chief librarians Zenodotus and Aristophanes carefully introduced early breathing marks, accent marks, and quiet punctuation stops here. Readers anywhere hear clean Greek poetic rhythm smoothly aloud from neat margins. Silent ink marks preserve clear voice onto cream leaves.",
        "rec_es": "A mitad del balcón reposan rollos con poemas antiguos de Homero. Sabios del lugar inventan acentos y puntos claros para leer mejor. Pequeñas marcas oscuras dan ritmo suave a cada verso. Todo descansa en sus cajas.",
        "plot_es": "Te detienes a mitad de la galería alta frente a nichos limpios con ediciones reales de los poemas de Homero. Aquí sabios de Alejandría añaden primeros acentos, pausas y signos claros. Esas marcas dan música serena a cada verso antiguo. Todo reposa en orden tibio.",
    },
    41: {
        "act_en": "Examining a nearby niche closed quietly behind lattice cedar shutters, you spot slender rolled scrolls bound peacefully in saffron and dusty purple silk ribbons. Small round baked-clay bullae stamped cleanly with museum seals dangle smoothly from linen ties. Those seals mark verified master copies tucked safely away from hasty hands. Soft yellow lamp glare crosses woven lattice squares.",
    },
    42: {
        "act_en": "Turning slightly from the shelves toward the central atrium void, you look over hundreds of resting cedar cubbies below. Tall hanging bronze lamp bowls glow steadily without waving a single spark. Keepers blend clear olive oil carefully with salt crystals before dusk so zero smoke curls upward. Everything across both gallery tiers breathes quiet timeless permanence.",
    },
    43: {
        "act_en": "Advancing ten smooth strides further along the quiet cedar floor, you notice mild rain smell thinning softly with fragrant wild thyme. Dry bay leaves rest gently inside open cedar shelf trays beside rolled works. Ancient Alexandrian caretakers tuck dried bay leaves and cedar shavings beside precious scrolls against paper insects. Clean woodland freshness fills the calm upper balcony.",
        "plot_es": "Avanzas diez pasos blandos por el suelo alto y notas olor de lluvia mezclado con tomillo y laurel seco en bandejas de cedro. Cuidadores antiguos ponen hojas de laurel junto a rollos valiosos para alejar insectos sin humos. Ese aroma limpio llena el balcón. Tu respiración baja tranquila.",
    },
    44: {
        "act_en": "Stopping softly beside an arched corner stone niche, you see carved stone water dishes used for moistening dry ink cakes by daylight. Clear water sits perfectly still like liquid glass inside pale limestone bowls. Upper timber beams shield every smooth dish cleanly away from stray wind drafts. Leaning slightly outward, you hear coastal rain dripping down bronze gutter chains.",
    },
    45: {
        "act_en": "Crossing gently past an upper botanical wing, you view quiet scrolls filled with plant sketches drawn carefully by Mediterranean travelers. Olive branches, lotus leaves, and date palms rest sketched neatly in brown iron-gall ink. Glassed cedar frames hold early seeds and botanical leaves alongside written epics. Walking softly past quiet wooden cases slows your resting pulse evenly.",
        "rec_es": "Vitrinas de madera muestran dibujos finos de olivos y flores de loto. Viajeros reúnen semillas y láminas claras desde costas del mar. El trazo marrón descansa quieto bajo luz tibia. Tu pulso baja lento al pasar.",
        "plot_es": "Pasas tranquilo por un ala superior con libros botánicos ilustrados por viajeros del mar. Miras dibujos limpios de ramas de olivo, lotos y palmeras en tinta marrón dentro de vitrinas de cedro. Sabios antiguos reúnen semillas y láminas junto a relatos. Mirar esas formas calma tu pulso.",
    },
    47: {
        "act_en": "Glancing softly along quiet upper rows indexed carefully with carved bone shelf pins, you recall quiet Alexandrian craft. Royal librarians compare every newly copied scroll cleanly against earlier manuscripts from Athens, Rhodes, and Pergamum. Patience and careful light turn fragile plant stalks into lasting sanctuaries of human memory. Tonight countless written pages ask only calm repose.",
        "rec_es": "Marcas blancas de hueso señalan estantes altos con copias antiguas de Atenas. Manos pacientes cuidan cada tallo fino de papiro con respeto. Esta noche ninguna página exige esfuerzo alguno. Todo espera quieto hasta mañana.",
        "plot_es": "Miras por las filas altas marcadas con clavijas de hueso y recuerdas cómo sabios comparan copias limpias traídas de Atenas, Rodas y Pérgamo. Paciencia, luz mansa y manos cuidadosas vuelven frágiles plantas memoria viva. Hoy ninguna página pide trabajo ni esfuerzo. Todo duerme tranquilo.",
    },
    49: {
        "plot_es": "Al llegar al descanso inferior paras junto a cortinas blancas de lino recogidas cerca de aros con lámparas de bronce. Brillo de aceite tibio sale de un rincón tranquilo de estudio tres pasos adelante sobre losas limpias. Llega olor dulce de manzanilla y miel. La lluvia suena suave afuera.",
    },
    51: {
        "rec_es": "Las mesas bajas guardan estilos de hueso y rollos ordenados junto al muro. Los escribas apagan las antorchas grandes del pasillo central. Solo queda encendido el rincón frente a las columnas con lluvia. Llegas lleno de calma.",
        "plot_es": "Pasas dos mesas bajas de cedro con traducciones cerradas y punzones de hueso colocados rectos junto a pesas de bronce para la medianoche. Los escribas apagan antorchas grandes y dejan solo un rincón acogedor frente al pórtico bajo lluvia. Tus pies avanzan ligeros. Todo invita al descanso.",
    },
    56: {
        "plot_es": "Subes ambas piernas con calma sobre lino crema seco y tiendes un borde suave sobre tus rodillas sin apretar nada. Tejedores antiguos logran telas ligeras que respiran sin enfriar el cuerpo. Afuera cruza la lluvia plateada frente a la luz cálida del bronce. Respiras más despacio.",
    },
    57: {
        "act_en": "Gazing serenely toward the low cedar study shelf beside you, you reflect quietly on how half a million delicate reed manuscripts survive beside storms. Thick porous limestone blocks drink excess night dampness cleanly all season long. Continuous oil braziers and raised cedar coffers protect stored rolls inside. Bitter cedar oil and shaded wind louvers keep linen sleeves crisp across centuries.",
        "rec_es": "Piensas cómo sobrevive tanto papiro antiguo junto al mar húmedo. Muros anchos de piedra seca detienen la humedad de la lluvia. Estantes elevados de cedro con aceite amargo cuidan cada rollo. La calma antigua protege el saber.",
        "plot_es": "Miras sereno el estante bajo de cedro y piensas cómo medio millón de obras frágiles resisten junto a tormentas del mar. Piedra gruesa absorbe excesos de aire húmedo con calma. Braseros tibios, cofres elevados de cedro y aceite amargo guardan seco el lino. La previsión protege toda obra.",
    },
    62: {
        "plot_es": "Pasas dos dedos despacio bajo las letras limpias y sientes la trama fina donde cañas verticales encuentran tiras horizontales hace siglos. Ese grano natural vuelve la planta seca papel agradable al tacto bajo luz tibia. Afuera sigue cayendo lluvia constante. Todo sentido descansa en paz.",
    },
    66: {
        "rec_es": "Arriba sobre tu asiento ves flores doradas dentro de cuadros azul oscuro. El techo limpio y quieto mantiene colores amables bajo luz suave. Ninguna sombra inquieta molesta tus ojos cansados desde las esquinas. La geometría calma descansa arriba.",
        "plot_es": "Alzas la vista hacia los casetones pintados sobre tu asiento y sigues flores doradas suaves dentro de cuadros de yeso azul oscuro. La sombra protegida guarda tonos serenos bajo luz de aceite. Ningún detalle agita tus ojos fatigados. Todo reposa manso arriba.",
    },
    72: {
        "plot_es": "Conservas solo la sensación mansa de cedro seco, té tibio con miel que se borra dulce de la boca y reflejos bajos en el bronce pulido sobre tu lecho quieto. Afuera la lluvia de otoño se vuelve niebla ligera de costa. Nada espera mañana con prisa. La noche guarda cuidado firme.",
    },
    74: {
        "plot_es": "Te hundes más profundo contra cojines densos de lino y notas cómo los muros gruesos mantienen fuera todo aire fresco de la costa. Un calor suave se junta bajo la tela sobre rodillas, caderas y brazos sueltos sin pesar en tu pecho. Tus párpados caen a medias. La luz dorada luce mansa.",
    },
    76: {
        "rec_en": "Tucking one relaxed hand beneath soft flax folds brings deep calm. Steady warmth moves along resting fingertips with zero need to open scrolls tonight.",
    },
    79: {
        "plot_es": "Más allá de las columnas oscuras empieza la lluvia a separarse en hilos más ligeros que pasan despacio por bordes húmedos de mármol. Gotas sueltas suenan apenas sobre el estanque oscuro antes de borrarse en ondas mansas. El aire huele a ciprés limpio. Respiras más profundo.",
    },
    82: {
        "act_en": "Tracing your own smooth gentle breathing without trying to lengthen a single rise, you realize ribs already follow one slow ocean wave cadence. Inhale draws mild wet coastal cedar easily inward. Exhale washes heavy muscle stiffness cleanly downward through calves and heels. Warm blanket air stays completely still beneath thick cushions while sleep waits close.",
        "plot_es": "Observas tu respiración sin dirigirla ni alargar ningún movimiento y notas que pecho y costillas siguen solos una ola lenta de mar. Entrar aire trae aroma fresco de cedro. Soltar aire lleva cualquier cansancio abajo por piernas y talones. El sueño espera cerca.",
    },
    87: {
        "rec_es": "Recuerdas suave palabras simples que llegan junto a lámparas y lluvia. Ninguna tarea difícil ni examen existe detrás de esta noche tranquila. Cada frase pertenece cómoda a mesas tibias y piedra serena. Aprender aquí fluye como respirar.",
        "plot_es": "Recuerdas suave cómo frases sencillas en español llegan junto a lámparas, tablillas de papiro y lluvia mansa sin examen alguno. Cada palabra pertenece cómoda a mesas de madera, té con miel y columnas cubiertas. Soltar sin perseguir deja paz. Aprender fluye natural.",
    },
    90: {
        "act_en": "One last calm look from beneath half-closed lids sees translucent alabaster stone glow like warm pale honey beside your cedar headrest. No flickering flame edge startles your resting eyes. Even golden peace sits gently beside five hundred thousand quiet sleeping scrolls. As breathing settles deep into night rhythm, heavy eyelids drop smoothly shut into slumber.",
    },
    94: {
        "rec_en": "Gentle pauses lengthen naturally after soft exhales in deep midnight calm. Countless poems, star charts, and histories wait serenely inside linen wraps until quiet morning returns.",
    },
    95: {
        "rec_en": "Carved translucent calcite glows deep warm orange around a noiseless flame. Dried bay scent and coastal calm linger faintly behind peaceful closed eyelids tonight.",
    },
    98: {
        "rec_en": "Effortless closed eyelids, slack cheeks, and a resting tongue feel completely light. Neck weight surrenders smoothly into plump reed-stuffed flax bolsters inside stone stillness.",
    },
    105: {
        "rec_en": "Attention dissolves smoothly away from limbs toward pure wordless warmth tonight. Natural slow breathing glides beneath faint honey ceiling glow wrapping sleeping Alexandria.",
    },
    107: {
        "plot_es": "Sobre la mesa estrecha junto a tu almohada baja despacio el tono traslúcido del alabastro desde ámbar cálido hasta brasa tenue de penumbra. Casi nada de aceite resta ya en el cuenco blanco mientras sombra tranquila sube por los estantes. Aire fresco pasa junto a cortinas quietas. El tiempo parece parar.",
    },
}

# Helper to rewrite REC_EN (make 2 sentences if 1 sentence, bump 24w to 25-26w)
def fix_rec_en(sid: int, text: str) -> str:
    if sid in EXACT_FIXES and "rec_en" in EXACT_FIXES[sid]:
        return EXACT_FIXES[sid]["rec_en"]
    s = sents(text)
    w = len(words(text))
    if 2 <= len(s) <= 3 and 25 <= w <= 35:
        return text
    if len(s) == 1:
        # Split cleanly at major conjunctions preserving 25..35 words
        for sep in [" while ", ", while ", " as ", ", as ", " before ", " until ", " where ", ", and ", " and "]:
            idx = text.find(sep)
            if idx != -1:
                left = text[:idx].rstrip(", ").strip()
                right = text[idx + len(sep):].strip()
                if len(words(left)) >= 7 and len(words(right)) >= 7:
                    right = right[0].upper() + right[1:]
                    if not right.endswith("."):
                        right += "."
                    cand = f"{left}. {right}"
                    cw = len(words(cand))
                    if 25 <= cw <= 35 and 2 <= len(sents(cand)) <= 3:
                        return cand
        # Fallback if 'while/as' split left right < 7 words: try any comma split
        for m in re.finditer(r",\s+", text):
            left = text[:m.start()].strip()
            right = text[m.end():].strip()
            if len(words(left)) >= 6 and len(words(right)) >= 7:
                for lead in ["and ", "while ", "as "]:
                    if right.lower().startswith(lead):
                        right = right[len(lead):]
                        break
                right = right[0].upper() + right[1:]
                cand = f"{left}. {right}"
                if 25 <= len(words(cand)) <= 35 and 2 <= len(sents(cand)) <= 3:
                    return cand
    return text

# Helper to trim REC_ES strictly from 41..45 words -> 36..40 words without losing meaning or breaking 4-5 sentence structure
REDUNDANT_MODIFIERS = [
    (r"\bdel todo\b", ""),
    (r"\bpor entero\b", ""),
    (r"\bentera\b", ""),
    (r"\bentero\b", ""),
    (r"\bmuy\b", ""),
    (r"\btodavía\b", ""),
    (r"\bcompletamente\b", ""),
    (r"\bsuavemente\b", ""),
    (r"\btranquilos\b", ""),
    (r"\btranquilas\b", ""),
    (r"\btranquilo\b", ""),
    (r"\btranquila\b", ""),
    (r"\bsuaves\b", ""),
    (r"\bsuave\b", ""),
    (r"\blimpios\b", ""),
    (r"\blimpias\b", ""),
    (r"\blimpio\b", ""),
    (r"\blimpia\b", ""),
    (r"\btibios\b", ""),
    (r"\btibias\b", ""),
    (r"\btibio\b", ""),
    (r"\btibia\b", ""),
    (r"\bmansos\b", ""),
    (r"\bmansas\b", ""),
    (r"\bmanso\b", ""),
    (r"\bmansa\b", ""),
    (r"\boscuros\b", ""),
    (r"\boscuras\b", ""),
    (r"\boscuro\b", ""),
    (r"\boscura\b", ""),
    (r"\bfrescos\b", ""),
    (r"\bfrescas\b", ""),
    (r"\bfresco\b", ""),
    (r"\bfresca\b", ""),
    (r"\bcalmos\b", ""),
    (r"\bcalmas\b", ""),
    (r"\bcalmo\b", ""),
    (r"\bcalma\b", ""),
    (r"\bfinos\b", ""),
    (r"\bfinas\b", ""),
    (r"\bfino\b", ""),
    (r"\bfina\b", ""),
    (r"\bantiguos\b", ""),
    (r"\bantiguas\b", ""),
    (r"\bantiguo\b", ""),
    (r"\bantigua\b", ""),
]

def fix_rec_es(sid: int, text: str) -> str:
    if sid in EXACT_FIXES and "rec_es" in EXACT_FIXES[sid]:
        return EXACT_FIXES[sid]["rec_es"]
    cur = text
    w = len(words(cur))
    if 25 <= w <= 40:
        return cur
    # Trim 1 modifier per sentence from the end or longest sentences until <= 40 words
    parts = [s.strip() + "." for s in sents(cur)]
    for pat, repl in REDUNDANT_MODIFIERS:
        if len(words(" ".join(parts))) <= 39:
            break
        # remove from longest sentence that contains pat (except avoid removing standalone noun 'calma' after 'en ' or 'con ' or 'mucha ')
        order = sorted(range(len(parts)), key=lambda i: len(words(parts[i])), reverse=True)
        for idx in order:
            if pat in (r"\bcalma\b", r"\bcalmo\b") and re.search(r"\b(?:en|con|mucha|toda|hay|da|trae|guarda|pide|siente)\s+" + pat.strip(r"\b"), parts[idx], re.I):
                continue
            new_s = re.sub(r"\s+" + pat, repl, parts[idx], count=1)
            new_s = re.sub(r"\s+", " ", new_s).replace(" .", ".").strip()
            if new_s != parts[idx] and len(words(new_s)) >= 5:
                parts[idx] = new_s
                break
    return " ".join(parts)

def transform_part(scenes):
    out = []
    for sid, act_en, tgt_es, tr_en, rec_en, rec_es, plot_es in scenes:
        f = EXACT_FIXES.get(sid, {})
        act_en = f.get("act_en", act_en)
        tgt_es = f.get("tgt_es", tgt_es)
        tr_en = f.get("tr_en", tr_en)
        plot_es = f.get("plot_es", plot_es)
        rec_en = fix_rec_en(sid, rec_en)
        rec_es = fix_rec_es(sid, rec_es)
        out.append((sid, act_en, tgt_es, tr_en, rec_en, rec_es, plot_es))
    return out

def format_part_py(var_name: str, header: str, scenes, hook=None) -> str:
    lines = [header]
    if hook is not None:
        lines.append("HOOK_000 = (")
        for h in hook:
            lines.append(f"    {h!r},")
        lines.append(")")
        lines.append("")
    lines.append(f"{var_name} = [")
    for sid, act_en, tgt_es, tr_en, rec_en, rec_es, plot_es in scenes:
        lines.append(f"    ({sid},")
        lines.append(f"     {act_en!r},")
        lines.append(f"     {tgt_es!r}, {tr_en!r},")
        lines.append(f"     {rec_en!r},")
        lines.append(f"     {rec_es!r},")
        lines.append(f"     {plot_es!r}")
        lines.append("    ),")
    lines.append("]")
    lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    p1 = transform_part(SCENES_1_54)
    p2 = transform_part(SCENES_55_108)
    Path("tmp/alexandria_part1.py").write_text(
        format_part_py("SCENES_1_54", "# Scenes 000..054 (ACT_1..ACT_3 + matching RECALL_1 + PLOT_TARGET_1)", p1, hook=HOOK_000),
        encoding="utf-8",
    )
    Path("tmp/alexandria_part2.py").write_text(
        format_part_py("SCENES_55_108", "# Scenes 055..108 (ACT_4..ACT_6 + matching RECALL_2 + PLOT_TARGET_2)", p2),
        encoding="utf-8",
    )
    print("Rewrote alexandria_part1.py and alexandria_part2.py.")
