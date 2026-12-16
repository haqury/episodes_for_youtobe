#!/usr/bin/env python3
"""Apply all fixes from docs/last_problem.md and analogous audit findings across S07/EP02."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from alexandria_part1 import HOOK_000, SCENES_1_54
from alexandria_part2 import SCENES_55_108
from alexandria_part3 import SCENES_109_162

NEW_HOOK_000 = (
    HOOK_000[0],
    "Around you in an atmospheric reconstruction of Ptolemaic Alexandria around two hundred forty-five before the common era, warm Mediterranean rain whispers softly across the quiet limestone colonnade of the Great Library. Later ancient accounts give the Mouseion a legendary collection of half a million papyrus scrolls, resting completely dry inside cedarwood pigeonholes alongside Callimachus's one hundred twenty-volume catalog beneath steady bronze oil lamps.",
    HOOK_000[2],
)

# Dict of sid -> dict of field overrides: act_en, tgt_es, tr_en, rec_en, rec_es, plot_es
PATCHES: dict[int, dict[str, str]] = {
    8: {
        "act_en": "Pausing beside a wide cedar receiving chest resting on low bronze feet, you notice two freshly copied papyrus rolls resting atop its dry plank lid. A later account by Galen describes how books found aboard incoming ships at the Great Harbor were copied onto fresh Nile papyrus. Clean copies returned to their owners beside the quay. Treasured original manuscripts stayed safely inside the royal collection.",
        "rec_en": "Two unrolled papyrus copies rest neatly atop a cedar receiving chest beside tall pillars. A later account by Galen tells how shipboard books were copied onto fresh papyrus for the collection.",
        "rec_es": "Dos rollos de papiro descansan encima de un arca seca de cedro. Un relato posterior de Galeno cuenta cómo los escribas copian libros hallados en barcos. Guardan los originales dentro de estas salas secas. Devuelven copias limpias a los dueños.",
        "plot_es": "Paras junto a un arca ancha de cedro sobre patas bajas de bronce y ves dos rollos recién copiados sobre su tapa lisa. Un relato posterior de Galeno cuenta cómo los escribas copian en papiro nuevo libros hallados en los barcos del puerto. Entregan copias limpias a los dueños y guardan los originales en la colección.",
    },
    9: {
        "act_en": "Leaning near the dry cedar chest, you notice each cream papyrus roll sleeps safely tucked inside an unbleached linen sleeve against dust and dampness. A slender cedarwood tag called a sillybos dangles quietly from its linen cord. Neat red-ink author titles let scribes identify scrolls without unrolling delicate fibers. Thoughtful order keeps countless fragile works calm across decades.",
        "plot_es": "Al mirar de cerca el arca ves cada rollo crema dormido dentro de una funda limpia de lino crudo frente al polvo y la humedad. Una tablilla delgada de madera llamada sílibo cuelga del cordón con título rojo para reconocer el texto sin desenrollarlo. Ese cuidado sereno protege miles de obras frágiles durante décadas.",
    },
    11: {
        "tgt_es": "La luz ilumina todo el patio.",
        "tr_en": "Light illuminates the whole courtyard.",
    },
    14: {
        "act_en": "Looking smoothly down both wings of the soaring timber hall, you marvel at row upon row of pale cream papyrus cylinders resting cleanly side by side. Each cubby holds neatly wrapped scrolls grouped gently by subject, poet, and language inside fragrant resinous cedar. No dusty clutter weighs down tall wooden ledges anywhere along the gallery. Warm beeswax and sweet cedar fill your chest as you breathe slowly.",
        "tgt_es": "Hay silencio entre estantes de madera.",
        "tr_en": "There is silence among wooden shelves.",
        "plot_es": "Miras por ambas alas de la sala alta y ves innumerables cilindros crema de papiro descansando ordenados lado a lado. Cada casilla guarda rollos envueltos por tema, poeta e idioma dentro de cedro oloroso. Ningún polvo ni peso turba los estantes altos. Respirar cedro y cera tibia relaja tu pecho.",
    },
    15: {
        "act_en": "Down the right reading aisle beside a tall bronze stand, a mild Alexandrian scribe in clean white linen sits seen softly from behind. Before a low wooden lectern, he slips his thin reed calamus pen neatly inside a brass case. Rising without sound, he walks gently out through a far arched doorway. His warm reading lamp remains beside the empty lectern.",
        "rec_es": "A la derecha junto a un soporte de bronce reposa un escriba de espaldas. Viste túnica blanca de lino y guarda su pluma. Sale despacio por un arco en silencio. La lámpara tibia sigue encendida.",
    },
    16: {
        "rec_en": "Thick outer stone walls and high cedar clerestory louvers guide humid sea air safely upward and away from fragile scrolls. Silent engineering keeps thousands of stored works dry tonight.",
        "plot_es": "Al caminar por tres tramos de estantes de cedro sientes un calor seco mantenido por muros gruesos de piedra. Muy arriba bajo celosías de madera sale el aire húmedo hacia fuera antes de rozar las fibras finas del papiro. Esa arquitectura callada protege miles de obras sin humo ni ruido.",
    },
    17: {
        "tgt_es": "El papiro antiguo tiene etiquetas de madera.",
        "tr_en": "The ancient papyrus has wooden tags.",
    },
    18: {
        "act_en": "Standing evenly in the center of the grand Hall of Scrolls, you hold the whole quiet rhythm of Alexandria at once. Outside, coastal Mediterranean rain washes polished limestone streets without hastening midnight. Inside, fragrant cedar shelves, glowing bronze lamps, and vast rows of rolled voices wait completely serene. Your shoulders rest low as you walk onward toward Callimachus's great catalog gallery.",
        "rec_es": "Desde el centro sientes el ritmo quieto de toda la noche. Afuera la lluvia sigue cayendo sobre las losas de la ciudad. Adentro las lámparas cuidan miles de rollos guardados. Avanzas hacia la galería.",
        "plot_es": "De pie en el centro de la gran Sala de los Rollos sientes todo el pulso calmo de Alejandría. Afuera la lluvia costera limpia lava la ciudad sin apresurar la medianoche. Adentro esperan estantes de cedro, lámparas tibias y miles de rollos callados. Avanzas lento hacia la galería del catálogo.",
    },
    19: {
        "plot_es": "Entras en la galería serena de pilares de cedro y caminas sobre losas anchas de piedra caliza apenas entibiadas por lámparas de bronce sobre soportes altos. Columnas cuadradas dividen nichos llenos de cilindros de barro y cajas de madera con letras en ocre rojo. Tiras de tela blanda apagan cada pisada en silencio.",
    },
    29: {
        "rec_es": "Una línea clara separa el suelo seco del patio mojado. Dentro, las losas reflejan la luz dorada. Fuera, el agua cubre la piedra oscura. El refugio se siente tibio y seguro.",
    },
    33: {
        "act_en": "Beside the smooth sheet rest crisp split reed calamus pens cut carefully from stiff Nile riverbank reeds beside twin hollow ceramic dishes holding matte black ink cakes. Ancient scribes ground fine pine lampblack together with filtered river water and mild yellow acacia gum so clear dark letters dried rapidly without smudging paper. Turning a dry cake slightly beneath soft light reveals smooth velvet-black texture. Patient hands shaped every stroke.",
    },
    35: {
        "act_en": "Lifting your gaze lightly to the brass armillary sphere beside pale ink dishes, you notice interlocking graduated metal rings linked with the astronomer Eratosthenes. Here in Alexandria he studied geography and sky motion. In later years he measured Earth's circumference by comparing a vertical rod's solstice shadow here against shadowless noon sun in Syene. Tonight those silent brass rings shine calmly beside the lamp.",
        "rec_en": "Eratosthenes's interlocked brass armillary rings sit silently beside dark ink dishes tonight. Years later he measures Earth's curve comparing solstice shadows here against shadowless sun in Syene.",
        "rec_es": "Los aros de bronce reposan quietos junto a la tinta. Eratóstenes compara luego la sombra de una vara en Alejandría con el sol en Siene. Sus círculos brillan bajo la llama tibia. Las estrellas inspiran paz.",
        "plot_es": "Alzas la vista hacia la esfera armilar de bronce junto a platos de tinta y ves anillos graduados usados por Eratóstenes. Este astrónomo compara después la sombra de una vara en Alejandría con el sol sin sombra en Siene durante el solsticio de verano. Esta noche los aros descansan quietos. El metal brilla suave.",
    },
    36: {
        "rec_es": "Te alejas de la mesa del escriba. Miras una escalera de piedra que sube hacia una galería alta de cedro. El aire fresco de la lluvia baja despacio por los escalones. La escalera conduce al balcón superior.",
    },
    37: {
        "act_en": "Stepping out along the upper cedarwood balcony gallery, you look serenely down across two shadowed levels of endless scroll cubbies arranged around the glowing main hall. Warm bronze oil lamps mounted high along timber columns paint smooth honey pools across carved cedar railings and quiet plank floorboards. Open arched clerestory windows line the upper left wall. Crisp misty sea-rain air drifts cleanly overhead.",
    },
    38: {
        "rec_es": "Junto al arco alto ves la lluvia plateada. Las gotas pasan junto al alero de bronce. Abajo, las olas del puerto suenan más suaves que el roce del lino. El sonido llega desde el puerto lejano.",
    },
    40: {
        "act_en": "Stopping calmly halfway down the upper gallery, you gaze across low open timber bays stacked with Alexandrian editions of Homer's Iliad and Odyssey. Here early scholar Zenodotus edited Homeric verses, while later librarians such as Aristophanes of Byzantium expanded breathing marks, accent marks, and quiet punctuation stops. Readers anywhere hear clean Greek poetic rhythm smoothly aloud from neat margins. Silent ink marks preserve clear voices on cream leaves.",
        "rec_en": "Midway down the gallery rest Homeric epics edited by Zenodotus and later Alexandrian scholars. Early accents and punctuation marks let readers hear pure poetic rhythm easily.",
        "rec_es": "A mitad del balcón reposan rollos con poemas antiguos de Homero. Zenodoto y sabios posteriores añaden marcas y acentos claros para leer mejor. Pequeñas señales oscuras dan ritmo suave a cada verso. Todo descansa en sus cajas.",
        "plot_es": "Te detienes a mitad de la galería alta frente a nichos limpios con ediciones de los poemas de Homero. Zenodoto edita textos antiguos aquí, y sabios posteriores añaden primeros acentos, pausas y signos claros. Esas marcas dan música serena a cada verso antiguo. Todo reposa en orden tibio.",
    },
    41: {
        "tgt_es": "La seda rodea los rollos antiguos.",
        "tr_en": "Silk wraps the ancient scrolls.",
        "rec_en": "Behind cedar lattice shutters rest sealed master scrolls tied neatly in saffron and purple silk ribbons. Stamped clay bullae gleam softly inside warm lamp shadows.",
    },
    42: {
        "act_en": "Turning slightly from the shelves toward the central atrium void, you look over hundreds of resting cedar cubbies below. Tall hanging bronze lamp bowls glow steadily without waving a single spark. Keepers trim linen wicks neatly around clear olive oil before dusk so clean golden flames hold steady light. Pale cedar beams shine warmly above both quiet gallery tiers.",
        "rec_en": "Looking across the open central hall from above, you watch steady bronze oil bowls glow below. Trimmed wicks burn pure olive oil cleanly beneath quiet wooden rafters all night.",
        "rec_es": "Miras desde lo alto el gran salón central lleno de luz dorada. Ningún humo turba el aire bajo el techo de madera. Los guardianes cuidan aceite puro en lámparas limpias de bronce. Toda la sala respira tranquila.",
        "plot_es": "Giras hacia el hueco central desde arriba y contemplas cientos de casillas en sombra iluminadas por cuencos colgantes de bronce muy abajo. Ninguna llama tiembla ni suelta humo hacia las vigas con aceite claro de oliva y mechas limpias. Ambos pisos respiran calma pura.",
    },
    43: {
        "rec_es": "Hojas secas de laurel y tomillo descansan en bandejas de cedro. Estas hojas protegen los rollos de los insectos. El aroma de las hierbas llena la galería. El aire huele a plantas frescas.",
    },
    44: {
        "tgt_es": "El agua queda quieta en los cuencos.",
        "tr_en": "The water stays still in the bowls.",
        "rec_es": "Cuencos de piedra guardan agua quieta como vidrio claro. Están en un nicho junto al arco. Afuera, la lluvia cae por cadenas de bronce. El agua permanece dentro de los cuencos.",
        "plot_es": "Paras junto a un nicho de piedra en esquina que guarda cuencos tallados para ablandar tinta seca de día y ves agua quieta como cristal. Ningún soplo mueve esa superficie mansa adentro. Afuera cae lluvia tibia por cadenas de bronce hacia el patio calmo.",
    },
    45: {
        "act_en": "Crossing gently past an upper botanical wing, you view quiet scrolls filled with plant sketches drawn carefully by Mediterranean travelers. Olive branches, lotus leaves, and date palms rest sketched neatly in warm sepia mineral ink. Glassed cedar frames hold early seeds and dried leaves alongside written epics. Your steps grow slower beside the wooden cases.",
        "rec_en": "Glassed wooden cases in the upper wing display neat sepia-ink botanical sketches of olive twigs, lotus blossoms, and date palms. Early Mediterranean voyages filled these quiet illustrated shelves.",
    },
    48: {
        "act_en": "Descending slowly down narrow western cedar steps bordered cleanly by a waist-high smooth cypress balustrade rail, you let your right palm glide lightly down polished wood worn smooth across decades. Step follows step smoothly without jarring your ankles or raising any audible tap beneath dark beams. Soft lamp light rises peacefully to meet your shoulders from a quiet ground-level scholar courtyard corner. Cool air stays fresh.",
        "rec_en": "You descend quiet western cedar steps smoothly under warm beam glow. Your palm glides easily along smooth cypress wood down toward a sheltered ground-level scholar study alcove.",
    },
    50: {
        "tgt_es": "La lluvia cae fuera del pórtico.",
        "tr_en": "The rain falls outside the portico.",
    },
    51: {
        "act_en": "Walking past two low cedar chest tables holding resting rolled translations and tiny bone styluses laid neatly parallel beside bronze weights, you see everything prepared cleanly for midnight quiet. Scribes extinguished extra ceiling torches hours ago, leaving only one warm sheltered scholar corner lit beside open rain-washed columns. Your feet feel warm, supported, and light across smooth polished pale limestone blocks. Quiet shadows settle along the benches.",
        "rec_en": "Extra hall torches sit extinguished now beside neat bone styluses and resting rolled translations. Only one sheltered scholar study stays warmly lit beside calm rainy portico pillars.",
    },
    52: {
        "act_en": "Pausing just inside the quiet threshold overlooking the dark colonnade outside, you listen calmly while distant night breeze moves barely across wet lotus leaves along the courtyard pool. Warm rain sounds even steadier and softer down here near ground level than high beneath upper eaves. No footsteps echo anywhere across the resting papyrus shelves. Only calm water, dry cedar, and warm lamp light remain.",
        "rec_en": "Inside the sheltered threshold, soft ground-level rain patters evenly over wet courtyard lotus leaves. No footsteps stir across countless resting scrolls behind warm wooden doors.",
        "rec_es": "Desde el umbral escuchas gotas tocar hojas mojadas de loto afuera. Aquí abajo el sonido constante de la lluvia suena más blando. Ningún paso rompe el descanso de miles de rollos guardados. Quedan solo agua, cedro y luz.",
        "plot_es": "Te detienes junto al umbral tranquilo mirando el pórtico oscuro y escuchas la brisa mover apenas hojas húmedas de loto en el estanque. Aquí abajo la lluvia suena aún más pareja y suave que en lo alto. Miles de rollos descansan sin pasos.",
    },
    57: {
        "act_en": "Gazing serenely toward the low cedar study shelf beside you, you reflect quietly on how thousands of delicate reed manuscripts survive beside storms. Thick porous limestone blocks drink excess night dampness cleanly all season long. Continuous oil braziers and raised cedar coffers protect stored rolls inside. Bitter cedar oil and shaded wind louvers keep linen sleeves crisp across centuries.",
        "rec_en": "You reflect on how countless papyrus scrolls survive beside coastal storms inside thick dry limestone walls. Raised cedar coffers and bitter cedar oil keep linen sleeves crisp.",
        "plot_es": "Miras sereno el estante bajo de cedro y piensas cómo miles de obras frágiles resisten junto a tormentas del mar. Piedra gruesa absorbe excesos de aire húmedo con calma. Braseros tibios, cofres elevados de cedro y aceite amargo guardan seco el lino. La previsión protege toda obra.",
    },
    58: {
        "rec_en": "You wrap both hands around the warm red pottery cup beside an alabaster lamp. Gentle chamomile heat eases smoothly into tired fingers beneath quiet honey-toned light.",
    },
    59: {
        "act_en": "Lifting a tiny glazed clay lid beside the teacup, you stir half a wooden spoonful of pale Alexandrian blossom honey gently through warm floral infusion. Fine amber swirls vanish cleanly inside smooth pale liquid without loud clinking against clay walls. Taking one small warm sip lets gentle vanilla and honeyed herb comfort travel peacefully down your throat. Warm steam fades above the wooden tray.",
        "tgt_es": "El té con miel tiene gusto dulce. Tu cuerpo descansa cómodamente.",
        "tr_en": "The tea with honey has a sweet taste. Your body rests comfortably.",
        "rec_en": "You stir pale desert honey smoothly into chamomile tea beside the reading stand. One gentle warm sip fills your throat with mild sweetness inside the quiet room.",
    },
    60: {
        "act_en": "Setting your warm clay cup steadily back onto its wooden coaster ring, you gaze mildly across the open cedar shelf beside the reading stand. Neatly sorted papyrus cases gleam soft amber along smooth wood edges oiled once each autumn season. Beside a rolled history scroll rests one slim cedar cylinder holding peaceful Hellenistic nature verse written in even calm Greek hand. You reach toward the shelf without any hurry.",
        "rec_en": "You set the clay cup calmly onto its wooden coaster beside the bench. Your hand lifts a slim cedar box holding peaceful Hellenistic nature verse on cream papyrus.",
    },
    61: {
        "rec_en": "You slip loose the linen cord across your wooden stand. Two serene columns of clean reed-ink verses unroll smoothly praising still harbors, gentle winds, and high quiet stars.",
    },
    62: {
        "tgt_es": "Un poema antiguo habla de estrellas. Cada palabra queda muy clara.",
        "tr_en": "An ancient poem speaks of stars. Every word stays very clear.",
        "rec_es": "Tus dedos sienten la textura suave de fibra fina de papiro. El poema antiguo habla de estrellas con palabras muy claras. Afuera sigue cayendo lluvia mansa contra los arcos largos de piedra. Cada sentido descansa en paz completa.",
    },
    63: {
        "act_en": "Rolling the tranquil papyrus softly back around twin smoothed cedarwood handles called umbilici, you align both pale cream edges smoothly without forcing dry corners. Slanted ivory ends feel warm and smooth as polished river stones between both thumbs. Slipping its thin unbleached linen sleeve gently back over pale rolls keeps ink safe until morning sun returns. Orderly rest finishes one small quiet chapter.",
        "rec_en": "You roll pale papyrus gently back around smooth cedarwood handles without bending corners. The tidy manuscript slips cleanly inside its unbleached linen sleeve beside warm alabaster light.",
    },
    65: {
        "act_en": "Stretching your back gently downward into soft wool bolsters behind your spine, you feel smooth Alexandrian cedar support every vertebra completely free of sharp knots. Warm pale flame from two bronze lamps draws calm round circles across carved wood eaves above your head. Far across the silent scroll bays behind closed cedar doors, rows of written works rest in shadow. Soft bronze glow lingers along the ceiling planks.",
        "tgt_es": "La luz dorada ilumina las vigas. Los rollos descansan en silencio.",
        "tr_en": "The golden light illuminates the beams. The scrolls rest in silence.",
        "rec_en": "Leaning deep into soft wool bolsters on the cedar daybed, you feel warm bronze light soothe ceiling beams. Countless scrolls sleep calmly inside closed cedar bays nearby.",
        "rec_es": "Apoyas toda la espalda sobre cojines blandos de lino egipcio. La luz dorada dibuja aros quietos en las vigas altas de madera. Muy cerca duermen miles de rollos antiguos en silencio. Tu espalda reposa cómoda sin prisa.",
    },
    66: {
        "act_en": "Looking smoothly upward along shaded painted ceiling coffers above your seat, you trace faded gold-leaf rosettes resting calmly inside deep blue plaster squares. Daytime sunshine never scorched these high sheltered alcoves, leaving cool dark indigo pigment velvety and mild beneath oil light. Across clean upper corners hang zero cobwebs or hanging cords to catch worried eyes. Calm geometry rests effortlessly overhead.",
    },
    67: {
        "tgt_es": "La lluvia cae más despacio ahora sobre el jardín.",
        "tr_en": "The rain falls more slowly now over the garden.",
        "rec_es": "Más allá de las columnas cae la lluvia más lenta sobre el jardín. El aire después de llover entra dulce en tu pecho. Los setos de laurel brillan quietos bajo este techo seguro. No queda nada que arreglar.",
    },
    69: {
        "rec_en": "You rest your cheek softly against a combed flax bolster stuffed with sweet reeds. Gentle coastal drizzle melts cleanly into thick stone vaults while your jaw loosens completely.",
    },
    70: {
        "act_en": "Reaching out lightly with lazy fingertips, you snuff the farthest tall standing taper inside your study corner gently beneath its tiny bronze bell snuffer. Soft beeswax-and-olive warmth curls cleanly once upward and fades right inside dry evening air without smoke. Only two steady golden lamps keep burning gently beside your wooden reading stand now. Warm evening twilight deepens pleasantly across cedar and limestone shelves.",
        "tgt_es": "Queda menos luz en la sala. Dos lámparas siguen encendidas.",
        "tr_en": "Less light remains in the room. Two lamps remain lit.",
        "rec_en": "With gentle fingertips you snuff the farthest lamp beneath its small bronze bell. Two steady golden olive-oil flames remain, softly illuminating dark wood and smooth limestone around you.",
        "rec_es": "Apagas con cuidado una lámpara lejana usando una campana pequeña de bronce. Quedan solo dos lámparas encendidas alumbrando el rincón tranquilo de madera. Menos luz descansa sobre los estantes y las losas limpias. El aire tibio queda quieto.",
    },
    71: {
        "act_en": "Wrapping both arms gently across warm flax folds resting neatly over your middle, you let slow thoughts about ships, papyrus reeds, catalogs, and distant lighthouses soften into warm amber stillness. Every historical memory here stays completely friendly, asking neither quiz answers nor memorized dates before sleep arrives. Warm Alexandrian night wraps securely around thick dry walls like a faithful friend. Your shoulders settle evenly into the cushions.",
        "rec_en": "You fold both arms lightly over warm linen across your chest. Thoughts of harbor ships, catalogs, and lighthouses dissolve softly inside cozy walls asking nothing before sleep.",
    },
    72: {
        "act_en": "Holding only calm sensation now of dry cedar scent, warm honey chamomile tea fading off your palate, and low golden lamp glow flickering mildly along polished bronze lips, you settle completely still across the scholar's daybed. Far outside along limestone eaves, thin autumn rain softens toward peaceful coastal mist. Nothing awaits tomorrow morning in any hurry. The quiet night settles over Alexandria.",
    },
    74: {
        "tgt_es": "Tu cuerpo siente calor bajo el lino. La luz dorada es suave sobre la piedra.",
        "tr_en": "Your body feels warmth under the linen. The golden light is soft on the stone.",
        "rec_es": "Muros gruesos detienen el frío del mar afuera en la noche. El lino guarda calor grato sobre rodillas, manos y brazos relajados. Tus párpados caen a medias bajo la luz dorada suave sobre la piedra. Todo el rincón queda tranquilo.",
        "plot_es": "Te hundes más profundo contra cojines densos de lino y notas cómo los muros gruesos mantienen fuera todo aire fresco de la costa. Un calor suave se junta bajo la tela sobre rodillas, caderas y brazos sueltos sin pesar en tu pecho. Tus párpados caen a medias. La luz dorada es suave.",
    },
    75: {
        "rec_es": "El sonido del agua en el estanque suena ya tan suave como lana. Ningún viento fuerte cruza los muelles ni los jardines dormidos afuera. Toda la ciudad antigua descansa sobre calles sin carretas ni voces. Estás seguro en este refugio.",
    },
    76: {
        "act_en": "Sliding one lazy hand slightly closer to your torso beneath folded cream flax, you feel calm even warmth beating steadily along relaxed fingertips. Nothing calls your fingers to unroll another scroll, turn a wooden handle, or trace ink strokes tonight. Simply feeling soft natural fiber against smooth skin offers plenty of quiet pleasure on its own. Your shoulders sink cleanly into soft wool bolsters.",
    },
    77: {
        "act_en": "Across the quiet desk edge, the right bronze oil dish dips toward its last clear spoonful of golden sesame oil. One smaller round flame shrinks quietly inward without fluttering or dropping soot onto smooth cedar corners. Soft amber gleam lingers mildly around pale glazed ceramic honey pots and carved cedar edges like warm sunset after dusk. Sharp edges along the wooden table soften inside low candlelight.",
        "tgt_es": "La lámpara brilla cada vez menos. El aceite baja en el plato.",
        "tr_en": "The lamp shines less and less. The oil lowers in the dish.",
        "rec_en": "On the cedar desk, the right oil lamp uses its last clear spoonful smoothly without smoke. The flame shrinks to a gentle twilight spark across quiet ceramic jars.",
        "rec_es": "Sobre el escritorio baja la llama derecha en el plato. Consume en silencio su última medida de aceite sin soltar humo alguno. El aceite baja despacio mientras la sombra cubre la sala. Cada borde oscuro se vuelve suave.",
        "plot_es": "Por el borde tranquilo de la mesa baja hacia su última cucharada la lámpara derecha de aceite dorado. Su llama redonda se vuelve más pequeña sin soltar hollín sobre el cedro. Luz tibia queda apenas sobre el barro vidriado.",
    },
    78: {
        "act_en": "Snuffing that quiet dimmer lamp effortlessly under one soft bronze cone, you watch a final pale breath of warm olive and cedar essence vanish straight into calm ceiling air. Instantly the scholar alcove grows noticeably softer, deeper, and gentler around your resting eyes. Only a lone alabaster oil flame stays softly glowing beside your table now. Darkness settles like warm velvet.",
    },
    80: {
        "tgt_es": "Tus hombros sueltan todo peso. Recuerdas cañas del río y tablillas.",
        "tr_en": "Your shoulders release all weight. You remember river reeds and tags.",
        "rec_es": "Bajas apenas la barbilla sobre la tela doblada bajo el cuello. Los hombros sueltan por completo todo el peso acumulado del día. Recuerdas cañas del río y tablillas limpias sobre cedro tibio. Nada pide prisa aquí.",
    },
    81: {
        "act_en": "Hearing scarcely a whisper now inside the grand timber library behind your shoulder, you sense rows of closed scrolls resting completely safe inside aromatic cedar compartments. Not a single wood scroll drops, rolls, or clicks anywhere in deep quiet darkness. Careful human craft from harbor pier to painted rafters sleeps harmoniously beside calm sea waters. Only warm timber stillness fills the dark hall.",
        "rec_en": "Behind your resting shoulder, countless wrapped scrolls rest utterly undisturbed inside fragrant cedar bays. Ancient craft and silent coastal tide share deep unbroken peace tonight.",
        "rec_es": "Detrás de tu hombro descansan miles de rollos en sus estantes. Ninguna pieza rueda ni cae dentro de la biblioteca silenciosa. Desde el puerto hasta el techo reina reposo constante. Solo queda calma tibia.",
        "plot_es": "Sin oír apenas un suspiro detrás de tu hombro sientes miles de rollos cerrados dormir seguros dentro de nichos de cedro oloroso. Ninguna madera suena ni se mueve en toda la oscuridad honda. Oficio antiguo y mar quieto comparten reposo.",
    },
    82: {
        "act_en": "Tracing your own smooth gentle breathing without trying to lengthen a single rise, you realize ribs already follow one slow ocean wave cadence. Inhale draws mild wet coastal cedar easily inward. Exhale washes heavy muscle stiffness cleanly downward through calves and heels. Warm air beneath the blanket stays completely still around soft cushions while sleep waits close.",
    },
    83: {
        "act_en": "Beyond the shaded eastern colonnade eaves, pale clouds scatter slightly apart above wet slate roofs, letting only faint mist soften dark indigo sky. Spare silver droplets slip occasionally off curved stone lips into still black water with long peaceful pauses between each tap. Inside your alcove, warm alabaster stone glows like an autumn ember against dark cedar grain. Contrast between wet cool dark and dry wool feels heavenly.",
        "tgt_es": "La lluvia suena lejos y suave. La piedra de alabastro brilla tibia.",
        "tr_en": "The rain sounds far and soft. The alabaster stone shines warm.",
        "rec_es": "Gotas sueltas caen con largas pausas desde los aleros del patio. La lluvia suena más lejos sobre mármol negro quieto. Adentro brilla la piedra de alabastro como brasa tibia en la noche. Toda la sala guarda calma.",
    },
    84: {
        "act_en": "Closing your heavy eyelids slowly all the way down, you retain only one warm apricot bloom behind velvet dark sight from the single bedside lamp. Without watching, you feel thick Ptolemaic walls and serene wet colonnades curving protectively around your peaceful seat. Simple gentle Spanish words rest quietly beneath conscious thought like smooth sea pebbles resting deep under clear still water. Soft lamp warmth wraps your forehead.",
    },
    85: {
        "tgt_es": "Tus manos descansan abiertas y tibias. Tus dedos descansan sin esfuerzo.",
        "tr_en": "Your hands rest open and warm. Your fingers rest without effort.",
        "rec_es": "Abres las manos sobre el lino suave. Las muñecas y los tobillos se relajan. Los huesos descansan sobre los cojines de lana. El cuerpo se siente pesado y cómodo.",
    },
    86: {
        "rec_es": "Afuera, las gotas caen en el estanque tranquilo. El agua queda lisa y silenciosa. El aire del mar trae aroma de pino. La brisa pasa junto a las columnas hacia el cedro seco.",
    },
    87: {
        "rec_en": "Simple Spanish words learned quietly beside oil lamps and cedar tags settle peacefully without study tasks. Memory rests as gently as slow breath inside cozy midnight warmth.",
        "rec_es": "Recuerdas suave palabras simples que llegan junto a lámparas y lluvia. Ninguna tarea difícil ni examen existe detrás de esta noche tranquila. Cada frase encaja bien con las mesas tibias y la piedra serena. Aprender aquí fluye como respirar.",
        "plot_es": "Recuerdas suave cómo frases sencillas en español llegan junto a lámparas, tablillas de papiro y lluvia mansa sin examen alguno. Cada palabra encaja con las mesas de madera, el té con miel y las columnas cubiertas. Soltar sin perseguir deja paz. Aprender fluye natural.",
    },
    88: {
        "tgt_es": "El lino tibio cubre tu hombro. La taza vacía reposa bajo luz baja.",
        "tr_en": "The warm linen covers your shoulder. The empty cup rests under low light.",
        "rec_es": "Subes el lino tibio hasta tu hombro cansado y descansas más cómodo. Quedas guardado entre madera y cojines mullidos lejos del frío nocturno. La taza vacía reposa junto al último aro de luz baja. Todo alrededor queda en silencio.",
    },
    89: {
        "act_en": "Breathing grows finer, softer, and slower until rising and falling linen across your chest barely lifts a hair's breadth beneath dim starlight. Outside the quiet arched opening, dark rain clouds drift cleanly seaward away from Alexandria toward empty Mediterranean horizon. First crisp silver stars begin sparkling silently above wet slate temple eaves in high deep indigo sky. Everything inside stone and wood rests completely.",
        "rec_en": "Soft breaths barely stir linen across your chest as damp clouds part seaward above dark temple eaves. Crisp Mediterranean silver stars twinkle gently overhead in clear sky.",
    },
    90: {
        "act_en": "One last calm look from beneath half-closed lids sees translucent alabaster stone glow like warm pale honey beside your cedar headrest. No flickering flame edge startles your resting eyes. Even golden peace sits gently beside rows of quiet sleeping papyrus scrolls. As breathing settles deep into night rhythm, heavy eyelids drop smoothly shut into slumber.",
        "plot_es": "Una última mirada suave bajo párpados casi cerrados ve la piedra traslúcida brillar como miel tibia junto a la cabecera de cedro. Ninguna llama tiembla ni distrae tus ojos mientras duermen miles de rollos en las salas vecinas. Tus párpados cierran en paz.",
    },
    91: {
        "act_en": "Deep inside the sheltered cedar-lined niche, one lone alabaster oil lamp burns low beside neatly closed linen-sleeved papyrus scrolls and smooth folded cream fabric. Outside across rain-washed portico flagstones, pale damp pavement gleams faintly under emerging high Mediterranean stars without a single cloud edge hiding horizon lines. Warm inner stillness gathers securely around wooden shelves and pillow bolsters. Folded linen rests evenly over your knees.",
    },
    92: {
        "tgt_es": "Toda la ciudad duerme en silencio. Los barcos se mecen en el puerto.",
        "tr_en": "The whole city sleeps in silence. The ships rock in the harbor.",
        "rec_es": "Tanto el vigilante del puerto como el escriba tranquilo duermen seguros ya. Toda la ciudad entera duerme en silencio hondo junto al mar oscuro. Los barcos quietos se mecen apenas sobre agua mansa y clara. Todo reposa seguro.",
    },
    94: {
        "rec_es": "Las pausas suaves duran un poco más después de cada exhalación. Los poemas, mapas de estrellas e historias esperan en fundas de lino. Esperan en silencio la mañana. Tu descanso no necesita cuidados.",
    },
    95: {
        "tgt_es": "La piedra brilla en tono naranja. El calor tibio queda contigo.",
        "tr_en": "The stone shines in an orange tone. Warm heat stays with you.",
        "rec_es": "La piedra fina brilla en un tono naranja cálido y suave. Ningún chasquido sale del aceite calmo dentro del cuenco antiguo. El calor tibio queda contigo sobre la tela blanda de lino. Todo descansa en quietud.",
    },
    96: {
        "rec_en": "Columns and pottery edges blur easily behind your smooth, cool forehead and closed eyes. Gentle ribs rise scarcely noticeably under soft cream linen folds tonight.",
        "rec_es": "Las columnas y las vasijas se vuelven borrosas. Tu frente se siente fresca y lisa. Tus ojos permanecen cerrados y tranquilos. El pecho sube apenas bajo el lino claro.",
    },
    97: {
        "act_en": "Along distant outer marble steps now washed gleaming clean by gentle departed clouds, faint cool silver droplets drop rarely off pale cornices into still courtyard water. Long quiet spaces between tiny water sounds draw deep sleepy calm outward across dark gardens. Inside your cedar alcove, thick unbleached wool keeps toes, knees, and fingertips evenly cozy against changing midnight air. Soft linen edges lie still beside your palm.",
        "rec_es": "Unas gotas caen desde el techo sobre el agua del patio. Entre los sonidos hay largas pausas. La lana mantiene tibios los dedos de manos y pies. El aire de medianoche está fresco.",
    },
    99: {
        "rec_es": "Lejos, la brisa del mar pasa bajo el faro blanco. El faro permanece quieto sobre el puerto. Las vigas de cedro protegen el descanso. El Mouseion queda en silencio.",
    },
    101: {
        "tgt_es": "El lino cubre los cojines de madera. Tu cuerpo descansa en paz.",
        "tr_en": "The linen covers the wooden cushions. Your body rests in peace.",
        "rec_es": "Giras apenas más cómodo dentro del lino fresco sobre cojines suaves de madera. La quietud queda llana y pareja como agua inmóvil dentro de un estanque. El lino cubre tu descanso en esta noche limpia. Tu cuerpo reposa en paz.",
    },
    102: {
        "act_en": "High across open sky holes over the wet courtyard outside, tiny dark cloud hems clear smoothly away, uncovering crystal-clear constellations sparkling gently over quiet Mediterranean coasts. Cool silver light spills noiselessly onto glossy wet black pool tiles and silent bronze gargoyle spouts. Zero wind whispers through wet fern leaves along quiet lower planters. Still water reflects pure starlight outside the columns.",
        "rec_en": "Wet cloud edges clear smoothly across the open courtyard sky, spilling pure cool starlight onto black pool marble. Silent bronze gargoyles gleam while damp ferns rest motionless.",
    },
    103: {
        "rec_es": "El aire huele a cedro y piedra mojada. La llama de alabastro se hace pequeña. Su luz parece color albaricoque. El aire fresco calma tu respiración.",
    },
    104: {
        "act_en": "Warm silence wraps around wooden chests holding thousands of quiet papyrus works without losing a single scroll or whisper across midnight darkness. Every harbor ship copy, royal title label, and neat botanical drawing sleeps gently inside cedar oil warmth. No step treads echoing pale limestone floors from lower hall through upper sky balcony. Limestone walls hold steady indoor warmth around your bed.",
        "rec_en": "Warm silence shelters thousands of wrapped papyrus scrolls from ship copies to botanical drawings. Thick limestone walls keep every empty hall and slumbering shelf secure.",
        "rec_es": "Silencio tibio abraza miles de obras cerradas en cedro oloroso. Copias de barcos, etiquetas y láminas antiguas descansan intactas en la oscuridad. Ningún paso suena por pisos bajos ni balcones altos esta noche. Estás protegido dentro del muro.",
        "plot_es": "El silencio tibio envuelve cofres de cedro con miles de escritos sin perder una sola línea por toda la oscuridad. Copias de barcos, etiquetas de madera y láminas botánicas duermen en orden. Ningún paso cruza los pisos vacíos.",
    },
    105: {
        "plot_es": "Dejas soltar la atención de rodillas y manos hacia una sensación de calor y calma hasta olvidar el roce del lino contra la madera. Todo peso desaparece parejo de cuello, frente y costillas tranquilas. Solo fluye el aliento lento.",
    },
    106: {
        "tgt_es": "Las estrellas brillan sobre el estanque oscuro. El cuerpo descansa sobre piedra antigua.",
        "tr_en": "The stars shine over the dark pool. The body rests on ancient stone.",
        "rec_es": "Imágenes mansas de pinos, plumas y mar tranquilo se borran despacio aquí. Las estrellas brillan sobre el estanque oscuro más allá de los pilares. El cuerpo descansa sobre piedra antigua y madera tibia. Todo queda en paz.",
    },
    107: {
        "act_en": "Across the narrow wooden table beside your pillow, pale translucent alabaster stone keeps fading peacefully down from warm apricot amber into dim dusk ember hue. Almost no oil remains inside the carved white bowl now, leaving calm wax-smooth darkness rising politely around quiet shelves. Cool clean night air after soft rain breathes endlessly steady beside still curtains. Pale stone catches the last amber spark.",
    },
    108: {
        "act_en": "Wrapped evenly from relaxed shoulders down to warm toes in fine dry Egyptian linen over thick wool cushions, you drift effortlessly toward the final quiet hour before midnight deep slumber. Outside wet fluted columns shine serenely beneath clear coastal constellations without wind or rain drops remaining. Inside cedar timber alcoves waits only tiny golden pearl warmth beside dark resting scrolls. You settle into complete rest.",
        "tgt_es": "Tus ojos se cierran en paz profunda. Buenas noches en Alejandría.",
        "tr_en": "Your eyes close in deep peace. Goodnight in Alexandria.",
        "rec_es": "El cuerpo y la mente descansan juntos, envueltos en lino seco. Afuera brillan constelaciones claras tras el paso lento de lluvia nocturna. Los ojos se cierran despacio junto a los rollos dormidos. Buenas noches en Alejandría.",
    },
    111: {
        "act_en": "Closing both eyes halfway then completely, you keep only a faint honey-gold circle behind soft lids from that single steady sesame-oil wick. Warmth gathered beneath smooth unbleached Egyptian flax stays even around calves, hips, and open forearms. Nothing inside countless resting scrolls stirs across quiet adjoining timber halls. Breath moves smoothly like calm harbor tide.",
        "rec_es": "Cierras los ojos despacio y ves solo un tono miel tras los párpados. El lino crudo mantiene calor parejo sobre piernas y brazos abiertos. En las salas vecinas duermen miles de rollos en paz. Tu aliento va suave como marea.",
    },
    113: {
        "tgt_es": "Cada gota cae más lejos ahora. La madera seca guarda calor tibio.",
        "tr_en": "Each drop falls farther now. The dry wood holds warm heat.",
        "rec_es": "Afuera caen gotas contadas con largas pausas sobre piedra mojada. El aire fresco queda detenido más allá de las gruesas pantallas de cedro. Cada gota cae más lejos mientras la madera seca guarda calor tibio. Adentro reina abrigo suave.",
    },
    116: {
        "tgt_es": "El lino cubre tus pies tibios. Tus dedos descansan libres.",
        "tr_en": "The linen covers your warm feet. Your fingers rest free.",
        "rec_es": "Tus palmas abiertas descansan blandas junto a pliegues suaves de tela. Ningún dedo busca plumas, mangos ni tapas de libros guardados. El lino cubre tus pies tibios mientras tus dedos descansan libres. Nada pide movimiento.",
    },
    117: {
        "act_en": "Inside adjacent cedar galleries behind quiet cypress partitions, Callimachus's one hundred twenty catalog scrolls stay safely inside dry sealed chests until daybreak returns. No reader walks past colonnades, and no scribe trims pens along stone counters tonight. Even the quiet harbor watchman under far outer eaves sits resting beside his shuttered bronze lamp. All Alexandria settles evenly toward deep sleep.",
        "plot_es": "En las galerías contiguas detrás de tabiques de cedro duermen secos los ciento veinte rollos del catálogo de Calímaco hasta la mañana. Ningún lector cruza los pórticos ni recorta plumas esta noche. Incluso el vigilante descansa junto a su farol. Toda Alejandría reposa.",
    },
    118: {
        "act_en": "Feeling your steady heartbeat slow like distant oar strokes fading softly across calm Nile lagoons, you settle gently deeper into heavy linen comfort. Chest and belly move upward merely half a finger's width on each unhurried rise. No sharp sensation stays anywhere along knees, spine, or relaxed heels. Warm amber dusk holds your body cleanly suspended between waking and dream.",
    },
    119: {
        "tgt_es": "Los charcos reflejan estrellas tranquilas. Todo queda en paz bajo el cedro.",
        "tr_en": "The puddles reflect calm stars. Everything stays in peace under the cedar.",
        "rec_es": "Charcos quietos afuera dejan de moverse al terminar la lluvia costera. Los charcos reflejan estrellas tranquilas entre nubes claras que se abren arriba. Adentro todo queda en paz bajo el cedro seco. La noche abraza tu rincón.",
    },
    122: {
        "tgt_es": "La luz de la lámpara baja despacio. Sombras oscuras rodean los muros de cedro.",
        "tr_en": "The lamp light lowers slowly. Dark shadows surround the cedar walls.",
        "rec_es": "La luz de la lámpara baja despacio dentro del alabastro tibio. Sombras oscuras rodean los muros de cedro sin bordes duros ni reflejos. Queda apenas una semilla tibia en el cuenco limpio. La noche entra tibia.",
    },
    126: {
        "act_en": "Letting even that faint orange glow fade gently behind soft velvet eyelids, you stay cradled comfortably inside Egypt's grand quiet library beneath a clear Mediterranean sky. Zero lamp crackle, zero breeze draft, and zero footsteps break the peace around cedar chests. Soft wool bolster holds your resting neck completely weightless. Night settles smooth, kind, and timeless around Alexandria.",
        "tgt_es": "El último brillo baja suave. Buenas noches bajo cielo despejado.",
        "tr_en": "The last glow lowers softly. Goodnight under clear sky.",
        "rec_es": "La sombra dulce borra toda forma detrás de tus ojos cerrados. El último brillo baja suave dentro de esta biblioteca tranquila de piedra. La almohada blanda sostiene tu cuello sin peso alguno. Buenas noches bajo cielo despejado.",
    },
    127: {
        "act_en": "Reclining completely still inside the darkened limestone alcove, you see past shadowed fluted marble columns toward misted sea-washed flagstones and emerging Mediterranean constellations above quiet Alexandria. Clear night skies shine calmly after warm rain finishes washing slate temple eaves clean. Beside your soft cedar bolster glows merely one dying bronze lamp ember casting barely a warm red-gold shadow. Shadowy columns frame quiet coastal starlight.",
    },
    129: {
        "act_en": "Across washed dark courtyard pavers outside the fluted pillars, residual thin moisture gleams quietly like polished obsidian mirror slabs reflecting distant star clusters. Not one leaf trembles along low potted ferns or dark laurel borders flanking open colonnade arches. Even distant Pharos harbor beacon beams look tiny, amber, and motionless far off toward the calm northern breakwater. Clear starlight rests flat upon still wet stone.",
    },
    130: {
        "act_en": "Allowing your resting chest to settle even flatter into smooth Egyptian linen folds, you notice shoulder blades melt evenly downward across firm cedar slats and layered wool padding. No cool draft slips anywhere underneath folded cream blanket borders tucked gently beneath your forearms. A soft, pleasant ease remains in your throat and jaw without any effort. Warm darkness tastes remarkably restful.",
    },
    131: {
        "act_en": "Inside silent adjacent chambers housing the vast royal collection, smooth limestone blocks hold stable nighttime coolness cleanly balanced against gentle daytime sun heat stored within thick walls. Cedar coffers, linen casings, and stamped clay bullae rest completely still through dark hours ahead. Not a single page turns itself or rustles across empty wood shelves. Caretaker silence watches over every line safely.",
        "rec_en": "Across adjoining halls, thousands of scrolls sleep undisturbed inside balanced limestone walls and cedar bays. Sealed linen sleeves rest untouched while patient silence protects every line.",
        "rec_es": "En salas contiguas duermen miles de rollos dentro de muros firmes. Cajas secas de cedro y fundas de lino mantienen intacta cada obra antigua. Todo libro duerme en calma hasta la luz del alba. La noche protege cada hoja.",
        "plot_es": "En las cámaras contiguas, los muros gruesos mantienen un temple sereno y parejo toda la noche sobre la vasta colección de rollos. Cofres de cedro, fundas de lino y sellos de barro reposan quietos. Ninguna hoja suena sobre las repisas. El silencio cuida cada línea.",
    },
    135: {
        "act_en": "Down along the eastern garden terrace outside open arches, gentle starlight touches glossy wet lotus petals floating quietly over the dark basalt mirror pool. Zero wind ripples break silver star reflections across flat water surfaces tonight. Faint fragrance of damp Mediterranean rosemary and garden mint lingers lightly near cool stone sills without entering your warm blanket corner. Wet petals gleam silently beside the stone basin.",
    },
    136: {
        "plot_es": "Recuerdas suave cómo palabras simples en español pasan entre losas del patio, braseros, tablillas de cedro y té con miel sin ningún esfuerzo. Palabras como luz, lluvia, libro y noche reposan como piedras tibias en arena blanda. Al llegar el sueño quedan seguras. Nada pide repaso.",
    },
    137: {
        "tgt_es": "Los lectores antiguos descansan en silencio. Sus libros cerrados esperan bajo techo seguro.",
        "tr_en": "The ancient readers rest in silence. Their closed books wait under a safe roof.",
        "rec_es": "Estos muros de cedro guardan recuerdos mansos de antiguos lectores tras tormentas. Los lectores antiguos descansan en silencio bajo noches claras. Sus libros cerrados esperan dentro de cajas secas bajo techo seguro. El reposo sigue igual hoy.",
    },
    141: {
        "act_en": "Letting attention drift lazily away from bedside ash toward quiet empty space behind dark lids, you float effortlessly over warm silent water of pure rest. Thoughts arrive scarcely half formed like faint silver clouds passing above empty beaches and dissolve kindly without leaving marks. Your breathing sounds quieter than soft dry silk folded slowly onto cedar wood. Still air cools softly past the dark archway.",
    },
    142: {
        "tgt_es": "El mar duerme bajo estrellas. Los barcos reposan en el puerto quieto.",
        "tr_en": "The sea sleeps under stars. The ships rest in the quiet harbor.",
        "rec_es": "En el puerto lejano los barcos reposan quietos sobre agua mansa. Ninguna campana ni remo rompe la quietud de los muelles húmedos. El mar duerme bajo estrellas claras sobre toda la costa. Todo el puerto descansa.",
    },
    143: {
        "act_en": "Feeling your whole resting spine lengthen easily across firm padded cedar slats, you let every small muscle along lower back and heels turn pleasantly heavy as warm clay. No chill enters through crisp Egyptian flax folded neatly under your ribs and collarbone. Darkness feels remarkably warm, friendly, and unhurried throughout silent halls. Folded linen holds cozy heat around your heels.",
    },
    145: {
        "act_en": "Wrapped completely inside darkened midnight peace inside the Great Library of Alexandria, you lie effortless and motionless beneath smooth woven flax and clean autumn warmth. High starlight from emerging clear constellations spills quietly past fluted stone columns onto dry portico borders without reaching sleeping eyelids. Behind quiet cedar doors, thousands of ancient papyrus rolls sleep peacefully undisturbed. Nothing moves except slow unhurried breath.",
        "rec_en": "Inside midnight darkness at Alexandria, crisp starlight touches wet portico edges politely from outside. Countless papyrus rolls sleep undisturbed behind cedar doors beside calm steady breath.",
        "rec_es": "En la medianoche oscura descansas ligero bajo tela limpia de lino. Luz de estrellas toca bordes del patio sin molestar tus ojos cerrados. Detrás de puertas firmes duermen miles de rollos tranquilos. Solo tu aliento lento sigue vivo.",
        "plot_es": "Envuelto por entero en la paz nocturna de la Gran Biblioteca reposas inmóvil bajo lino suave y calor manso de otoño. Luz de estrellas cruza columnas acanaladas sin rozar tus párpados cerrados. Atrás duermen miles de rollos. Nada se mueve salvo tu respiro.",
    },
    146: {
        "act_en": "Resting deeply without needing another image or thought to hold awake, you feel cool pure starlit coastal air freshen the distant doorway while your bed stays snugly warm. Shoulders, hips, calves, and wrists melt comfortably downward into soft combed cushions. Every daytime memory drops away calmly like dust settled down onto peaceful stone floors. Soft wool warms every resting ankle beneath the cloth.",
    },
    148: {
        "rec_es": "Tus manos abiertas pesan blandas junto a tu pecho tranquilo y tibio. Ningún gesto ni fuerza queda en tus dedos sueltos bajo lino suave. Tu aliento apenas se oye en la oscuridad dulce de la sala. Cada parte descansa sana.",
        "plot_es": "Al sentir tus manos abiertas y pesadas junto a las costillas tibias no sientes fuerza en las palmas ni en los dedos sueltos. Almohadas blandas cuidan tu cuello mientras la piedra exterior guarda silencio hondo. El aliento fluye apenas audible. Todo el cuerpo se restaura.",
    },
    152: {
        "act_en": "Letting simple steady Spanish words stay calmly nestled inside quiet memory beside olive lamps and cedar chests, you let conscious thinking drop fully into sleep. Every gentle phrase from tonight needs zero effort to stay ready until morning wakes naturally. Rest now is both your only task and sweetest destination across dark quiet Egypt. Cooled bronze lamps stand silent along the shelf.",
        "tgt_es": "Las palabras descansan junto a las lámparas. Todo queda en silencio.",
        "tr_en": "The words rest beside the lamps. Everything stays in silence.",
        "rec_es": "Las palabras suaves en español descansan junto a las lámparas de aceite y los cofres de cedro. No piden esfuerzo durante la noche. El descanso es tu única tarea ahora. Todo queda en silencio.",
    },
    155: {
        "act_en": "Sinking effortlessly past smooth drowsy heaviness into open unmeasured calm, you hear neither raindrop nor distant surf beyond outer marble porticos anymore. Slow even breath touches dry pillow linen barely perceptibly like warm summer twilight air crossing quiet desert grass. Both ankles and wrists rest loose and heavy against warm wool padding. Everything inside and outside holds silent balance.",
    },
    156: {
        "act_en": "Remaining peacefully tucked beneath soft linen beside motionless cedar pillars, you sense how gentle starlight watches calmly from high cloudless sky over ancient harbor stones. Zero worries linger inside quiet shoulders, relaxed jaw, or soft resting eyes tonight. Even deep darkness here feels kind, familiar, and endlessly gentle like an old friend keeping quiet company. Warm wool folds hold steady comfort overnight.",
    },
    157: {
        "tgt_es": "El laurel seco descansa en madera tibia. Tu pecho sube apenas en calma.",
        "tr_en": "The dry bay leaves rest on warm wood. Your chest rises barely in calm.",
        "rec_es": "Tu pecho sube apenas bajo tela clara en calma honda y limpia. El laurel seco descansa en madera tibia junto a piedra lavada. Nada pide movimiento ni atención hasta el nuevo día. Todo reposa en silencio.",
    },
    160: {
        "act_en": "Allowing the final thread of waking awareness to dissolve quietly into warm linen softness beneath clear ancient stars, you drift wholly free inside dark protective hush. Every scroll inside countless wooden cubbies stays peaceful until sunlit morning breeze touches wet harbor columns again. Nothing needs doing, counting, or holding anywhere inside midnight stillness. Only deep gentle sleep fills all space.",
        "rec_en": "Final waking threads dissolve smoothly into soft flax warmth beneath ancient stars tonight. Countless ancient scrolls wait quietly inside cedar bays until sunlit dawn returns.",
        "tgt_es": "La noche es tuya en silencio. El sueño llega en paz profunda.",
        "tr_en": "The night is yours in silence. Sleep arrives in deep peace.",
        "rec_es": "El último hilo despierto se borra suave entre tela tibia de lino. Numerosos rollos esperan tranquilos en sus cajas hasta la luz. La noche es tuya en silencio bajo cielo limpio. El sueño llega en paz profunda.",
        "plot_es": "Dejas disolverse el último hilo de vigilia en la suavidad tibia del lino bajo antiguas estrellas en silencio protector. Cada rollo en miles de casillas descansa tranquilo hasta la brisa clara del alba. Nada pide ya cuidado alguno. Solo queda sueño hondo.",
    },
    161: {
        "act_en": "Breathing softly, evenly, and silently beneath folded flax and wool cushions, your body rests completely inside the quiet Great Library of Alexandria. Outside, silver stars hang steadily over washed stone avenues and still harbor waters without a breath of storm or hurry remaining anywhere along the coast. Inside cedar walls lingers pure midnight safety. Deep sleep cradles every quiet breath.",
    },
    162: {
        "act_en": "Midnight settles wholly calm across cedar shelves, wet limestone tiles, clear winter stars, and your soft dark sleeping alcove inside ancient Egypt. Every lamp rests dark, every coastal drop lies silent, and warm unbleached linen keeps you effortlessly comfortable from tired forehead to still feet. Sleep arrives fully, gentle, and deep inside the Library of Alexandria. Goodnight.",
    },
}


def apply_patches(scenes: list[tuple]) -> list[tuple]:
    out = []
    for row in scenes:
        sid, ae, te, tr, re_, rs, pe = row
        p = PATCHES.get(sid)
        if p:
            ae = p.get("act_en", ae)
            te = p.get("tgt_es", te)
            tr = p.get("tr_en", tr)
            re_ = p.get("rec_en", re_)
            rs = p.get("rec_es", rs)
            pe = p.get("plot_es", pe)
        out.append((sid, ae, te, tr, re_, rs, pe))
    return out


def format_scene_tuple(row: tuple) -> str:
    sid, ae, te, tr, re_, rs, pe = row
    return (
        f"    ({sid},\n"
        f"     {ae!r},\n"
        f"     {te!r}, {tr!r},\n"
        f"     {re_!r},\n"
        f"     {rs!r},\n"
        f"     {pe!r}\n"
        f"    ),"
    )


def write_part1(scenes: list[tuple]) -> None:
    lines = [
        "# Scenes 000..054 (ACT_1..ACT_3 + matching RECALL_1 + PLOT_TARGET_1)",
        "HOOK_000 = (",
        f"    {NEW_HOOK_000[0]!r},",
        f"    {NEW_HOOK_000[1]!r},",
        f"    {NEW_HOOK_000[2]!r},",
        ")",
        "",
        "SCENES_1_54 = [",
    ]
    for row in scenes:
        lines.append(format_scene_tuple(row))
    lines.append("]")
    lines.append("")
    (ROOT / "tmp" / "alexandria_part1.py").write_text("\n".join(lines), encoding="utf-8")


def write_part2(scenes: list[tuple]) -> None:
    lines = [
        "# Scenes 055..108 (ACT_4..ACT_6 + matching RECALL_2 + PLOT_TARGET_2)",
        "SCENES_55_108 = [",
    ]
    for row in scenes:
        lines.append(format_scene_tuple(row))
    lines.append("]")
    lines.append("")
    (ROOT / "tmp" / "alexandria_part2.py").write_text("\n".join(lines), encoding="utf-8")


def write_part3(scenes: list[tuple]) -> None:
    lines = [
        "# Scenes 109..162 (ACT_7..ACT_9 + matching RECALL_3 + PLOT_TARGET_3)",
        "SCENES_109_162 = [",
    ]
    for row in scenes:
        lines.append(format_scene_tuple(row))
    lines.append("]")
    lines.append("")
    (ROOT / "tmp" / "alexandria_part3.py").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    s1 = apply_patches(SCENES_1_54)
    s2 = apply_patches(SCENES_55_108)
    s3 = apply_patches(SCENES_109_162)
    write_part1(s1)
    write_part2(s2)
    write_part3(s3)
    print(f"Patched {len(PATCHES)} scenes across part1, part2, part3.")


if __name__ == "__main__":
    main()
