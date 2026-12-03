import json
import re
from pathlib import Path

ep_dir = Path("channels/LumaDreamLearnSpanish/playlists/S05_deep_space_scifi/episodes/EP01_observation_deck_nebula")
vp_lines = [l.strip()[7:].strip() for l in (ep_dir / "visual_prompts.md").read_text(encoding="utf-8").splitlines() if l.strip().startswith("PROMPT:")]
IMAGES = {i: re.sub(r",\s*16:9,\s*no text$", "", vp).strip() for i, vp in enumerate(vp_lines, 1)}

tail = json.loads(Path("/tmp/s05_tail_backup.json").read_text(encoding="utf-8"))

# Hook 000
HOOK_000 = [
    ("NARRATOR_NATIVE_en", 0.88, "Let the weight of the day drain smoothly down through your heels into the quiet deck beneath you. Unclench your jaw, drop your shoulders, and let your hands hang loose at your sides. Nothing from earlier asks for a single decision tonight while you walk slowly and rest."),
    ("NARRATOR_NATIVE_en_scene", 0.88, "Around you, a deep-space research starship drifts through calm midnight outside Earth, holding sea-level air beside a forty-light-year emission nebula and an icy ringed world. Beyond triple-pane silica glass at minus two hundred seventy degrees Celsius, frost never forms, stars never twinkle, and pure ice rings hang barely thirty feet thick."),
    ("NARRATOR_NATIVE_en_lantern", 0.88, "Most of this evening unfolds calmly in English, keeping every step effortless as you explore the ship at your own pace. Now and then, a short Spanish phrase enters softly and slowly, translated right beside the moment. There is no lesson waiting here and nothing you need to memorize before drifting off."),
]

# Scenes 001..072 (ACT_1 .. ACT_4)
# Each tuple: (id, act_en, tgt_es_or_None, tgt_tr_or_None, rec_en, rec_es, plot_es)
SCENES_1_4 = [
    # ==================== ACT 1 (001-018) ====================
    # Mini-stage 1 (001-006): Outer titanium corridor approach
    (1,
     "You step from the sleeping deck into a curved dark titanium corridor during the ship's twenty-four-hour midnight cycle. Warm amber floor strips trace a gentle curve toward the forward observation dome. Smooth boots meet matte composite decking that hushes every footfall completely. Smooth artificial gravity holds comfortable eight-tenths Earth weight beneath your knees.",
     None, None,
     "You step into a curved dark titanium corridor lit by warm amber floor strips during midnight watch. Smooth composite tiles soften every footstep under calm artificial gravity.",
     "Entras al pasillo curvo de metal oscuro bajo la noche tranquila. Luces bajas de color ámbar guían el camino adelante. Tus botas pisan un suelo firme sin sonido. La gravedad suave sostiene cada paso con calma.",
     "Entras desde la zona de descanso al pasillo curvo de titanio oscuro durante el turno de medianoche. Unas tiras bajas de luz ámbar marcan el borde mientras la gravedad cómoda acompaña cada pisada silenciosa sobre el suelo mate."
    ),
    (2,
     "Pausing just inside the quiet passage, you feel the calm scale of this two-hundred-forty-meter research vessel gliding forward. Silent ion propulsion drives the hull smoothly without roaring rockets or engine tremor. Thick matte ribs arch cleanly overhead in restful shadow. A steady low hum from hull stabilizers settles gently into your relaxed shoulders.",
     "La nave es grande y lenta.", "The ship is large and slow.",
     "Pausing inside the quiet passage, you sense the huge silent starship gliding smoothly without roaring rockets. Heavy dark metal ribs arch calmly overhead in peaceful shadow.",
     "Te detienes un momento dentro del pasillo tranquilo. La nave enorme avanza sin ruidos de motores. Arcos gruesos de metal oscuro suben sobre tu cabeza. Hay mucha calma en todo el camino.",
     "Te detienes un momento para sentir el tamaño sereno de la gran nave de investigación mientras se desliza sin vibraciones ni ruido de cohetes. Costillas gruesas de metal mate sostienen la estructura en penumbra sobre el pasillo largo."
    ),
    (3,
     "Resting one open palm lightly against the brushed titanium wall, you feel cool precision machined into every flush seam. Twelve nested shielding layers inside the outer hull balance starlight warmth against deep space cold outside. Dark rubber gaskets border each vertical panel neatly. Nothing along the long curved bulkhead vibrates, clicks, or rattles tonight.",
     None, None,
     "Your palm rests against the brushed titanium bulkhead layered cleanly for deep-space thermal protection. Neat dark seals border every smooth panel without vibration.",
     "Apoyas la palma abierta sobre la pared lisa de metal. Doce capas protegen el casco contra el vacío exterior. Juntas oscuras cierran cada unión sin dejar ruido. Ninguna vibración pasa por el pasillo.",
     "Apoyas una palma sobre la pared de titanio cepillado donde doce capas aislantes protegen el interior frente al vacío profundo. Las juntas oscuras sellan cada panel con precisión limpia sin dejar el menor temblor ni sonido metálico."
    ),
    (4,
     "Walking steadily onward beside the curved waist-high alloy handrail, you feel satin-smooth metal fit comfortably beneath your fingertips. The ship keeps interior cabin air balanced at twenty-one degrees Celsius and sea-level fourteen point seven pounds per square inch. Clean familiar pressure makes breathing feel identical to a mild night back on Earth.",
     None, None,
     "Your fingertips trace the smooth curved alloy handrail while cabin air stays at calm sea-level pressure and mild twenty-one degree warmth.",
     "Tus dedos siguen la barra curva de metal frío y liso. La cabina mantiene la presión suave igual a la Tierra. El aire tiene veintiún grados muy agradables. Respiras cómodo mientras caminas adelante.",
     "Avanzas despacio junto a la barandilla curva de aleación lisa mientras la nave conserva una atmósfera suave de veintiún grados y presión igual al nivel del mar. El aire familiar vuelve cada respiración fácil como una noche tranquila en la Tierra."
    ),
    (5,
     "Pausing beneath a narrow ceiling louver, you feel filtered oxygen and nitrogen drift silently downward over your brow. Quiet air ducts circulate fresh breath at walking speed so no sharp draft disturbs your sleeves. Subtle mineral clarity sweeps away daytime closeness completely. Every technical locker along the corridor remains latched flush and dark.",
     "El aire aquí es limpio.", "The air here is clean.",
     "Overhead ceiling louvers send a gentle flow of clean filtered oxygen across your forehead without noise. Closed lockers line the quiet matte corridor.",
     "Del techo alto baja un aire limpio y muy suave. Refresca tu frente sin hacer ruido fuerte. Todos los armarios del pasillo siguen cerrados y oscuros. No hay prisa en esta hora.",
     "Bajo una rejilla estrecha del techo recibes una corriente silenciosa de aire filtrado con oxígeno limpio y sin ráfagas molestas. La frescura mineral borra cualquier pesadez mientras los armarios técnicos continúan cerrados a lo largo de la curva."
    ),
    (6,
     "Rounding the final curve of the dark corridor, you spot twin frosted glass doors standing half open ahead. Through that tall vertical seam spills cool silvery-blue radiance from the forward observation bay. Amber floor strips stop cleanly beside the matte threshold strip. Behind the frosted panels waits wide starry openness.",
     None, None,
     "Ahead at the corridor end, twin frosted glass doors stand half open, spilling cool silvery-blue starlight across the dark threshold tiles.",
     "Al fondo del pasillo curvo hay dos puertas de cristal. Están medio abiertas hacia una sala azul. La luz pálida de las estrellas entra por la abertura. Las luces ámbar terminan justo en el umbral.",
     "Al terminar la curva del pasillo ves dos puertas dobles de cristal esmerilado medio abiertas hacia la proa. Por esa abertura vertical sale un resplandor azul plateado desde la gran sala mientras las luces bajas del suelo se detienen en la entrada."
    ),

    # Mini-stage 2 (007-012): Frosted doorway threshold, quiet watch crew trace, entering lobby
    (7,
     "Stepping onto the threshold pad, you watch both frosted glass panels glide silently apart into hidden wall pockets. Beyond the doorway in dimmed amber glow sits a quiet night-watch astrogator seen calmly from behind at a side telemetry console. Soft blue starlight filters past wide curved windows just ahead. Quiet living presence keeps the vessel welcoming without a word.",
     None, None,
     "Frosted doors glide open quietly into wall pockets, revealing a dimmed lobby where a night-watch astrogator sits calmly from behind at a side amber console.",
     "Las puertas de cristal se abren sin hacer ningún ruido. Adelante ves a una persona de guardia de espaldas. Está sentada en calma frente a una mesa ámbar. Afuera brilla el cielo azul oscuro.",
     "Al pisar la entrada las hojas de cristal esmerilado se deslizan en silencio dentro de la pared. Más adelante en penumbra ámbar ves de espaldas a una persona de guardia sentada con calma junto a la consola lateral bajo las ventanas estrelladas."
    ),
    (8,
     "Pausing at the open doorway arch, you rest two fingers briefly along its cool brushed titanium frame. Solid alloy holds clean midnight chill from the forward lounge without harsh dampness or vibration. Even as the starship glides between distant stars, the threshold remains motionless under your hand. No chime announces your unhurried arrival inside.",
     "El metal está frío al tacto.", "The metal is cold to the touch.",
     "Resting your fingers briefly on the doorway titanium frame, you feel cool solid alloy holding zero tremor as the vessel glides silently.",
     "Tocas apenas el marco grueso de la puerta. El metal está muy frío y firme al tacto. Ningún sonido ni aviso rompe la paz nocturna. La nave sigue quieta bajo tus dedos.",
     "Apoyas dos dedos sobre el marco sólido de titanio en la entrada abierta y notas un frescor limpio sin vibración alguna. Ningún timbre anuncia tu llegada mientras la estructura firme conserva el silencio de la guardia nocturna."
    ),
    (9,
     "Down to your left in soft amber screen glow, the seated watch officer finishes logging slow nebula drift coordinates. Rising unhurriedly with a covered metal cup, the navigator turns down a quiet port side passage without breaking your stillness. Nothing calls for conversation or orders across the floor. Calm crew routine leaves the whole forward bay peaceful.",
     None, None,
     "On the left in soft amber glow, the watch officer finishes logging drift notes and withdraws quietly down a side passage without breaking the calm.",
     "A la izquierda la persona de guardia termina su nota tranquila. Toma una taza oscura y sale sin prisa por un lado. Nadie habla ni interrumpe tu paso nocturno. La sala queda en paz.",
     "A la izquierda bajo un brillo ámbar muy bajo, quien hace la guardia termina de anotar el rumbo lento y se retira sin ruido por un pasillo lateral con su taza cerrada. El relevo deja la gran sala en calma absoluta."
    ),
    (10,
     "Stepping forward across the wide threshold, you leave the narrow amber-lit corridor cleanly behind your shoulders. Acoustic dome ribs curve overhead across a broad open bay dark against distant starlight. The composite floor feels wider and cooler under your soles than the hallway tiles. Subtle rubber traction grooves carry your boots cleanly forward.",
     None, None,
     "Stepping across the threshold leaves the narrow corridor behind as dark curved acoustic ribs open overhead above smooth composite floor tiles.",
     "Cruzas la entrada hacia el cuarto ancho de proa. Atrás queda el pasillo estrecho con su luz cálida. Sobre ti suben arcos oscuros hacia un techo alto. El suelo firme acompaña cada pisada.",
     "Das un paso adentro y dejas atrás el pasillo estrecho para entrar bajo grandes arcos acústicos curvos que abren la sala hacia las estrellas. El suelo compuesto se siente más amplio y fresco bajo las suelas con líneas suaves de agarre."
    ),
    (11,
     "Standing still for a breath on the wide deck plates, you feel even balance beneath both heels. Every matte composite slab joins flush without a raised edge or creaking seam anywhere underfoot. Faint blue nebula light reflects dimly across the smooth satin surface near your boots. Walking here asks zero tension from ankles or knees.",
     "El suelo es liso y firme.", "The floor is smooth and firm.",
     "Standing still on the wide composite plates, you notice smooth flush seams and faint blue starlight resting evenly beneath your boots.",
     "Te detienes sobre las losas oscuras del centro. El suelo es muy liso y firme bajo tus pies. Un poco de luz azul toca el piso oscuro. Tus piernas descansan sin ningún esfuerzo.",
     "Te quedas quieto un instante sobre las losas anchas donde cada unión queda completamente plana bajo los talones. Un reflejo tenue de la luz azul exterior suaviza el acabado mate sin producir deslumbramiento alguno."
    ),
    (12,
     "Behind you, both frosted glass doors slide smoothly back together on silent magnetic tracks. Warm corridor amber fades cleanly away behind the sealed pane until only deep space twilight fills the dome. Your pupils widen gently in the cooler blue radiance ahead. Not a single overhead lamp glares inside this darkened sanctuary.",
     None, None,
     "Behind you, the frosted glass doors glide shut on silent tracks, leaving only cool blue nebula light and calm twilight across the dome.",
     "Detrás de ti las puertas de cristal cierran en silencio. Desaparece toda luz cálida del pasillo interior. Ahora solo la luz azul de afuera entra suave. Tu vista descansa en la penumbra.",
     "Detrás de tu espalda las dos hojas esmeriladas vuelven a cerrarse sobre guías magnéticas silenciosas hasta ocultar la luz ámbar del pasillo. Ahora solo la penumbra azul del espacio llena la bóveda sin ningún foco alto molesto."
    ),

    # Mini-stage 3 (013-018): Entering the center of the observation bay & deck console
    (13,
     "You pause near the center of the wide forty-foot semicircular observation deck opening before the bow. Curved benches padded in slate wool line the dark floor facing outward toward the stars. Subtle indigo glow paints every soft rim and brass rail without harsh contrast. Ahead spreads a panoramic window rising smoothly from floor to ceiling.",
     None, None,
     "At the center of the wide semicircular observation deck, curved wool benches face a soaring panoramic glass dome opening onto blue nebula starlight.",
     "Llegas al centro de la gran cubierta curva de proa. Bancos largos de lana siguen el borde frente al cielo. Adelante sube un cristal ancho hasta el techo. Todo el espacio respira calma.",
     "Llegas al centro de la amplia cubierta semicircular de proa donde bancos bajos tapizados en lana gris siguen la curva frente al cosmos. Ante ti se abre una gran ventana panorámica continua que sube desde el suelo hasta la cúpula."
    ),
    (14,
     "Glancing toward the port bulkhead, you pass a dark recessed wall console resting quietly in shadow. One tiny green sensor dot glows steady behind smoked acrylic while an earlier watch thermos sits tidy beside a closed slate pad. Everything in life support runs silently at roughly eighteen decibels, quieter than a sleeping library. Nothing demands a glance or check.",
     "Hay una luz verde fija.", "There is a steady green light.",
     "Along the port bulkhead, a dark console holds one steady green sensor dot beside a tidy watch thermos while cabin systems hum softer than a library.",
     "Junto a la pared izquierda descansa una consola oscura. Allí brilla una luz verde pequeña y fija. Al lado queda un termo cerrado del turno anterior. El cuarto guarda un silencio profundo.",
     "Al mirar hacia el mamparo izquierdo pasas junto a una consola oscura donde un solo punto verde de sensor permanece fijo detrás del acrílico ahumado junto al termo ordenado de la guardia. Todo funciona en un murmullo más bajo que una biblioteca."
    ),
    (15,
     "Acoustic dark panels curving overhead swallow even the faint rustle of cloth as you breathe slowly. Every sound aboard the forward bay stays soft, round, and unhurried during late night watch. No alarms blink, no data feeds scroll, and no footsteps echo behind you. Only gentle peace stretches across the open crescent tiles.",
     None, None,
     "Curved acoustic panels overhead soften every tiny rustle of cloth while silent night watch keeps alarms dark and the crescent deck completely quiet.",
     "El techo curvo recoge todo sonido leve en la sala. No hay voces ni pantallas con texto brillante. Tampoco suena ningún paso detrás de ti. La cubierta oscura sigue completamente quieta.",
     "Los paneles acústicos del techo absorben hasta el roce leve de la ropa mientras avanza la noche a bordo. No hay pantallas con datos ni sonidos bruscos, solamente quietud serena sobre las losas oscuras de proa."
    ),
    (16,
     "Stepping gently forward again across the matte floor, you feel your pace slow naturally toward the glowing bow. Warm cabin air keeps your wrists relaxed while distant blue starlight widens across the curved ceiling. Each unhurried step feels lighter than the one before. Long hours of calm night sky wait just ahead.",
     None, None,
     "Stepping unhurriedly across the open floor toward the curved glass bow, your footsteps slow naturally as blue starlight widens overhead.",
     "Vuelves a caminar despacio por el piso oscuro hacia la proa. La luz azul del cielo llena poco a poco el techo curvo. Cada paso es más calmo que el anterior. Tienes toda la noche.",
     "Vuelves a caminar con soltura por el piso mate hacia la gran ventana curva mientras el resplandor azul del cielo se ensancha sobre tu cabeza. El ritmo natural de tus pasos se vuelve cada vez más suave y pausado."
    ),
    (17,
     "Each soft sole touches the floor silently with zero heel impact as you near the forward curve. You have nowhere else to walk except this calm observation deck overlooking stars. Shoulders settle smoothly down away from your ears before you even reach the rail. Unbroken stillness stretches out comfortably before your eyes.",
     "Cada paso es lento aquí.", "Each step is slow here.",
     "Silent soles meet the dark floor without impact as you approach the front curve, letting your shoulders drop cleanly before reaching the rail.",
     "Tus suelas pisan suaves sin golpear las losas oscuras. No tienes prisa por llegar al borde delantero. Tus hombros bajan despacio en esta penumbra azul. Cada paso es lento aquí.",
     "Cada pisada se posa sin ruido sobre la cubierta mientras te acercas al arco delantero. No tienes prisa ni obligación alguna, de modo que los hombros descienden con naturalidad antes de llegar a la barandilla."
    ),
    (18,
     "Stopping calmly at the forward edge of the deck, you meet a sleek horizontal rail of brushed brass and alloy. Directly beyond that slender bar sweeps a seamless composite window curving smoothly overhead into deep space. Blue and golden starlight pours softly over the matte floor tiles around you. Both hands rise easily to rest along the rail.",
     None, None,
     "Stopping beside a sleek brass and alloy guardrail, you look through seamless curved dome glass opening straight onto glowing blue and golden space.",
     "Te detienes frente a una barra lisa de metal. Más allá sube un cristal ancho hasta el techo alto. Una luz azul y dorada entra suave sobre las losas. Tus manos descansan sobre el borde.",
     "Te detienes ante una barandilla horizontal de latón y aleación pulida que recorre todo el frente curvo. Detrás de esa barra se eleva la bóveda continua de cristal transparente bañando el suelo oscuro con suave claridad azul y dorada."
    ),

    # ==================== ACT 2 (019-036) ====================
    # [IMAGE|04] at 019, [IMAGE|05] at 025, [IMAGE|06] at 031
    (19,
     "Resting both open hands lightly along the cool alloy guardrail, you face the twenty-foot transparent dome. At first glance, the curved window pane looks almost completely invisible against dark starlight. Only a faint pale reflection of your sleeves proves solid glazing stands in front. Calm engineering puts clear protection between your warm palms and vacuum.",
     None, None,
     "With both hands resting on the cool guardrail, the twenty-foot curved dome glass looks almost invisible except for a faint sleeve reflection.",
     "Apoyas ambas manos sobre la barra fría de metal. Miras a través del cristal enorme hacia el cielo abierto. El vidrio limpio parece casi invisible ante la oscuridad. Solo ves un leve reflejo tuyo.",
     "Con ambas manos apoyadas sobre la barandilla fresca contemplas la cúpula de seis metros de altura que al principio parece invisible ante la oscuridad. Solo el reflejo tenue de tus mangas delata el espesor limpio del cristal."
    ),
    (20,
     "Leaning slightly past the waist-high rail, you press your fingertips gently against the smooth composite glass. Fourteen centimeters thick, three laminated fused-silica layers bonded with clear resin hold fourteen point seven pounds of cabin air safely against open vacuum. A pleasant coolness meets your skin without rattling or bending. Nothing leaks past those curved titanium seals.",
     "El cristal es limpio y alto.", "The glass is clean and tall.",
     "Touching the fourteen-centimeter triple-pane fused-silica glass reveals smooth coolness effortlessly holding sea-level fourteen point seven psi air against deep vacuum.",
     "Pasas la barra y tocas el cristal grueso con tus dedos. Tres capas limpias sostienen el aire cálido de la cabina. Afuera queda el vacío sin aire ni presión. El cristal es limpio y alto.",
     "Te inclinas apenas sobre la barandilla para apoyar las yemas en el cristal compuesto de catorce centímetros de espesor. Tres láminas unidas de sílice fundida retienen con firmeza la presión de la cabina frente al vacío exterior."
    ),
    (21,
     "Right beyond that spotless triple glazing sits deep cosmic space near minus two hundred seventy degrees Celsius. Yet zero frost or ice beads touch the inner glass tonight because empty vacuum holds no wind or cold air molecules to steal cabin heat away. Gentle warm-air vents along the sill keep every inch dry and crystal clear.",
     None, None,
     "Even in minus two hundred seventy degree Celsius space, empty vacuum carries no cold wind to steal warmth, keeping inner triple glass dry and frost-free.",
     "Afuera hace un frío enorme bajo cero en el vacío. Pero sin aire ni viento no se pierde el calor fácil. Un aire tibio pasa junto al borde bajo. No hay hielo en el cristal.",
     "Al otro lado reina una temperatura cercana a doscientos setenta grados bajo cero, pero el cristal interior no acumula escarcha porque el vacío carece de aire que robe calor por convección y unas salidas tibias mantienen seca la superficie."
    ),
    (22,
     "Your eyes follow slender matte titanium mullions spaced twelve feet apart across the soaring canopy curve. Wide clear bays minimize visual interruption while carrying the immense outward pressure of indoor air cleanly into the hull ribs. Each narrow vertical strut vanishes softly into shadow against dark stars. Every seam along the window remains dry and silent.",
     None, None,
     "Slender titanium mullions spaced twelve feet apart carry outward air pressure into hull ribs while fading softly into shadow across the starry view.",
     "Unas barras finas de metal oscuro separan el gran cristal. Sostienen la fuerza del aire interior junto al casco fuerte. Las piezas estrechas se pierden en la sombra nocturna. Nada tapa el cielo amplio.",
     "Sigues con la mirada las finas nervaduras de titanio separadas casi cuatro metros entre sí para repartir hacia el casco la presión del aire interior. Cada montante oscuro se pierde en penumbra para dejar despejado el cielo nocturno."
    ),
    (23,
     "Laying your flat palm once more against the curved silica panel, you notice total quiet inside the window. Not even a tiny vibration crosses the bonded resin layers while the starship cruises steadily through midnight. Coolness feels soothing beneath your skin, never sharp or icy. Open space beyond looks dark, boundless, and deeply calm.",
     "El espacio es oscuro y frío.", "Space is dark and cold.",
     "Keeping one palm flat on the triple glass reveals complete stillness inside the bonded layers while boundless dark space waits calmly outside.",
     "Dejas la palma abierta sobre la superficie lisa y firme. Ningún temblor cruza por las capas claras del cristal. El espacio afuera es muy oscuro y frío. Adentro descansa la sala tibia.",
     "Vuelves a apoyar la palma abierta contra la lámina curva de sílice y compruebas que no transmite la menor vibración durante el crucero. El contraste entre el frío oscuro del exterior y la calma tibia interior resulta apacible."
    ),
    (24,
     "Drawing your hand back onto the alloy rail, you watch thousands of razor-sharp stars suspended outside in black vacuum. Unlike stars seen through Earth's shifting winds and humid sky, not a single distant sun flickers or twinkles out here. Every blue-white and pale gold pinpoint burns steady as a tiny lamp. Unmoving starlight rests easy on your eyes.",
     None, None,
     "Thousands of razor-sharp stars hang outside without flickering because no shifting atmosphere bends their light in empty deep-space vacuum.",
     "Retiras la mano y miras miles de estrellas fijas afuera. Sin viento ni aire que mueva su luz, nunca tiemblan. Cada punto blanco o dorado arde muy quieto. Tu vista descansa con ese brillo.",
     "Retiras la mano hacia la barra de aleación y observas miles de estrellas nítidas suspendidas en el vacío negro. Como aquí no existe una atmósfera agitada que desvíe los rayos de luz, ni una sola estrella parpadea jamás en el cielo."
    ),
    (25,
     "Standing beside the thick beveled glass edge and narrow titanium frame, you focus into jet-black pockets between clusters. Even while the research vessel cruises at orbital speed, foreground and distant suns look completely motionless across vast light-year depth. No city glow washes out the rich obsidian blackness between star trails. Every tiny dot holds its quiet station.",
     None, None,
     "Beside the beveled window edge, even while the vessel glides onward, stars across deep dark space lanes stay completely motionless and sharp.",
     "Miras por el borde limpio del cristal hacia huecos muy negros. Aunque la nave avanza suave, las estrellas parecen inmóviles. Ninguna luz de ciudad borra el cielo profundo. Todo está en orden.",
     "Junto al canto biselado del cristal observas franjas de negrura profunda entre cúmulos estelares donde ni siquiera la velocidad de crucero parece mover las estrellas lejanas. Sin resplandor urbano cerca, el negro del vacío guarda una pureza serena."
    ),
    (26,
     "Across the right arc of the glass, a dense silver star ribbon climbs calmly above the dark hull nose. Some suns glow cool frost-blue while older stars rest soft honey-gold beside them. Because nothing twinkles or shifts across the pane, your eyes do not strain to track a single flash. Vast motionless starfields quiet restless daytime thoughts effortlessly.",
     "Las estrellas no se mueven.", "The stars do not move.",
     "Across the right glass pane, blue-white and honey-gold stars form a calm steady band that stays motionless across the dark sky.",
     "A la derecha brilla una banda densa de luces blancas. Algunas estrellas muestran un tono dorado suave y quieto. Ninguna cambia de lugar en la ventana oscura. Las estrellas no se mueven.",
     "Por el paño derecho de la cúpula asciende una cinta tupida de soles blanco azulados y dorados que permanecen inmóviles sobre el cielo oscuro. Al no existir destellos cambiantes, tus ojos descansan sin esfuerzo sobre la bóveda."
    ),
    (27,
     "Turning your gaze slowly toward the center of the dome, you meet the glowing cosmic emission nebula ahead. Spreading smoothly across forty light-years of deep space, its radiant cloud looks solid as sunlit ocean mist. Yet cosmic gas inside holds fewer atoms per cubic inch than Earth's finest laboratory vacuum. Nearly empty space glows solely from hot starlight within.",
     None, None,
     "Ahead spreads a forty-light-year emission nebula whose radiant cloud actually holds fewer atoms per inch than an Earth laboratory vacuum.",
     "En el centro se extiende una nube luminosa muy amplia. Mide cuarenta años luz de ancho en el cielo. Aunque brilla llena de color, está casi vacía por dentro. Es gas muy ligero.",
     "Centras la vista en la gran nebulosa luminosa extendida a lo largo de cuarenta años luz ante la proa. Aunque parece una niebla espesa de luz, su gas ionizado contiene menos átomos por centímetro cúbico que el vacío de laboratorio en la Tierra."
    ),
    (28,
     "Inside that glowing cosmic veil, cool cerulean blue and misty violet blend without a single hard edge. Ionized oxygen and hydrogen light up softly around tiny newborn stars nestled deep within the folds. Farther out toward the quiet borders, glowing filaments feather gently into indigo darkness. Warmth inside the observation bay keeps your cheeks comfortable as you watch.",
     None, None,
     "Inside the forty-light-year veil, cerulean and violet ionized gas glows around newborn stars and feathers softly into dark indigo space.",
     "Dentro del velo cósmico brillan tonos suaves de azul y violeta. Estrellas jóvenes alumbran desde el centro esa niebla fina. Hacia los bordes el color se pierde en sombra oscura. Todo parece seda ligera.",
     "Dentro de aquel velo inmenso el oxígeno y el hidrógeno ionizados brillan en tonos cerúleos y violetas suaves alrededor de estrellas recién nacidas. Hacia los bordes exteriores la claridad se desvanece poco a poco en la penumbra índigo."
    ),
    (29,
     "Watching long pale tendrils of silver and ochre mist, you marvel at why the huge cloud looks frozen. Those luminous gas streamers actually sweep outward at tens of miles every second. Yet spread over forty light-years of distance, rapid motion takes centuries to shift even a hairline. To human eyes, forty light-years of rushing gas rests like painted silk.",
     "La nube es muy grande.", "The cloud is very large.",
     "Pale silver tendrils actually drift miles every second, yet over forty light-years of scale the vast cloud looks completely frozen like silk.",
     "Esos hilos claros se mueven rápido en el espacio real. Pero la distancia de cuarenta años luz es enorme. Por eso todo parece quieto como una tela pintada. La nube es muy grande.",
     "Observas los filamentos pálidos de plata y ocre maravillado por su apariencia inmóvil. Aunque el gas viaja a decenas de kilómetros por segundo, repartido sobre cuarenta años luz ese movimiento resulta invisible y parece seda congelada."
    ),
    (30,
     "Stepping half a foot closer to the composite pane, you trace towering vertical dust pillars rising behind the bow. Dark lanes of cold cosmic dust weave calmly across brighter turquoise folds like ink brushed in still water. Each shadowy arch adds peaceful three-dimensional depth without harsh flicker or glare. Your gaze glides smoothly up and down the glowing columns.",
     None, None,
     "Stepping closer to the glass, you follow towering dark cosmic dust pillars weaving calmly through bright turquoise mist without flicker.",
     "Te acercas un poco al vidrio para ver las columnas altas. Bandas oscuras de polvo cruzan por delante del gas azul. Esos relieves dan mucha profundidad tranquila a la vista. Nada brilla con fuerza.",
     "Te acercas medio paso al cristal para seguir con calma las altas columnas oscuras de polvo cósmico que recortan su silueta frente a la niebla turquesa brillante. Cada curva sombría añade profundidad serena sin ningún destello brusco."
    ),
    (31,
     "Gentle blue radiance from those forty-light-year pillars pours cleanly across the brushed alloy rail under your fingers. Even the dark floor tiles behind your boots pick up a soft cerulean sheen from the cloud. Cool turquoise glow rests calmly along your sleeves and resting knuckles. No indoor lamp competes with that quiet celestial wash of color.",
     "La nube tiene color azul.", "The cloud has a blue color.",
     "Gentle blue radiance from the glowing nebula pillars washes across the brushed alloy guardrail and dark composite tiles near your boots.",
     "La claridad suave de las columnas entra en la cabina. Pinta de azul fino la barra lisa de metal. También el suelo oscuro toma un brillo sereno y leve. La nube tiene color azul.",
     "La claridad azulada de aquellas columnas inmensas entra limpia por la cúpula hasta bañar la barandilla metálica bajo tus dedos y teñir suavemente las losas oscuras detrás de ti sin que ninguna lámpara compita con ella."
    ),
    (32,
     "Standing motionless before that towering cerulean curtain, you feel your breathing lengthen naturally to match the view. Cool filtered air enters evenly through your nose without effort or sound. Each slow exhale leaves your shoulders lighter against your resting sweater. Watching vast cosmic distance shrinks daytime worries until they disappear effortlessly.",
     None, None,
     "Standing motionless before the cerulean nebula curtains, cool cabin air deepens your calm breathing as daytime tension melts away effortlessly.",
     "Quietos los hombros frente al cristal, respiras más lento y parejo. El aire limpio entra fácil sin ruido en tu pecho. Mirar tanta distancia serena borra todo peso del día. Tu cuerpo queda ligero.",
     "Inmóvil ante el telón azul de la nebulosa dejas que tu respiración se alargue con el mismo ritmo pausado del paisaje. El aire limpio entra y sale sin esfuerzo mientras el tamaño del cielo borra cualquier preocupación diaria."
    ),
    (33,
     "Glancing sideways down both wings of the darkened dome, you appreciate the vast quiet space around you. Soft indigo twilight wraps empty wool benches and smooth brass railings along port and starboard alike. Every corridor bulkhead rests sealed and silent behind your back. You share this peaceful forward horizon with stars alone.",
     None, None,
     "Glancing sideways along both wings of the dome, soft twilight rests calmly across empty wool benches and sealed corridor bulkheads.",
     "Miras a ambos lados por toda la sala semicircular. Los bancos vacíos descansan en penumbra azul y calma. Las puertas del fondo siguen cerradas sin ningún ruido. Todo el espacio es tuyo ahora.",
     "Miras hacia ambos lados de la cúpula curva y contemplas la amplitud vacía de la cubierta bañada en penumbra índigo. Los bancos de lana y las barandillas laterales guardan silencio completo mientras las puertas traseras siguen cerradas."
    ),
    (34,
     "Along the upper arch of the glass dome, tiny clusters of young stars gleam like quiet embers inside deep cobalt. Their faint light softens cleanly where dark cosmic dust wraps smoothly around them. No sudden flash or sharp motion touches any pane of the curved window. Time slows down until minutes no longer matter.",
     None, None,
     "Tiny newborn stars gleam softly like quiet embers along the upper cobalt dome, wrapped gently in calm dark dust without sudden flashes.",
     "Arriba en la cúpula brillan pequeñas estrellas jóvenes dentro del azul. Su luz suave queda envuelta por nubes oscuras de polvo. Nada cambia de golpe en todo el cristal alto. El tiempo corre despacio.",
     "En lo alto de la bóveda transparente unas cuantas estrellas jóvenes lucen como brasas mansas dentro del azul profundo envueltas por velos de polvo oscuro. Ningún movimiento rápido cruza el cristal mientras las horas se vuelven livianas."
    ),
    (35,
     "Letting your forehead pause close to the cool glass for one peaceful moment, you soak in the silence. Inside the insulated shell, warm sea-level comfort wraps your hands and neck effortlessly. Outside across forty light-years, blue mist and unblinking stars stay poised in midnight balance. Deep serenity fills every inch of the curved observation bay.",
     "Hay mucha paz aquí dentro.", "There is great peace in here.",
     "Pausing calmly beside the cool glass dome, warm sheltered air inside and motionless stars outside create deep serenity across the deck.",
     "Acercas la frente apenas al cristal fresco por un instante. El aire interior cuida tu piel con calor amable. Afuera brillan las estrellas fijas y tranquilas. Hay mucha paz aquí dentro.",
     "Acercas apenas la frente al cristal fresco para disfrutar por un instante del equilibrio entre el aire tibio de la cabina y las estrellas inmóviles del exterior. Una paz honda ocupa cada rincón de la cubierta curva."
    ),
    (36,
     "Pushing gently back from the smooth alloy rail, you turn slowly toward the port side of the deck. Tucked behind a curved acoustic partition waits a cozy walnut-paneled lounge alcove. One honey-amber wall sconce casts warm evening glow over a cushioned wool bench and quiet tea console. Warm herbal tea waits just a few calm steps away.",
     None, None,
     "Stepping back from the guardrail, you turn toward a walnut-paneled port alcove where one honey-amber sconce lights a wool bench and tea console.",
     "Dejas atrás la barra de metal y miras hacia la izquierda. Allí espera una pequeña sala con paredes de madera cálida. Una lámpara dorada alumbra un banco de lana gris. Junto al asiento hay té tibio.",
     "Te separas despacio de la barandilla y giras hacia el costado de babor donde te espera un rincón acogedor revestido de nogal tras un tabique curvo. Un aplique de luz ámbar baña el banco de lana y la consola silenciosa de té."
    ),

    # ==================== ACT 3 (037-054) ====================
    # [IMAGE|07] at 037, TARGET at 038, 041, 044, 047, 050, 053
    (37,
     "Walking steadily across matte deck plates, you leave cool blue starlight softening behind your left shoulder. A warm pool of honey-amber lamp glow greets your eyes as you enter the sheltered nook. Vertical synthetic walnut slats line the back wall from floor to ceiling to soften every echo. The small alcove feels scaled closely for quiet evening comfort.",
     None, None,
     "Crossing matte deck plates toward the sheltered alcove, honey-amber sconce glow greets you along vertical walnut slats built to hush echoes.",
     "Cruzas la cubierta oscura hacia el rincón acogedor de madera. La luz azul queda suave detrás de tu hombro. Una lámpara tibia ilumina listones cálidos de nogal. Todo el espacio parece cercano y amable.",
     "Caminas por el piso mate hacia el rincón protegido dejando la claridad azul tras el hombro mientras la luz color miel del aplique te da la bienvenida. Listones verticales de nogal cubren la pared de suelo a techo amortiguando cualquier eco."
    ),
    (38,
     "Built cleanly along the curved outer edge stands a deep lounge bench upholstered in thick slate-gray wool. You sink unhurriedly into the center cushion and let both shoulders drop back against soft padding. Dense upholstery yields cleanly beneath your weight without a creak or shift. From this cozy seat, the vast blue nebula remains clearly framed ahead.",
     "El banco es ancho y suave.", "The bench is wide and soft.",
     "You sink into the wide slate-gray wool lounge bench whose silent cushioning yields comfortably while framing the distant blue nebula ahead.",
     "Te sientas con calma en el asiento gris de lana. Los cojines suaves sostienen bien tu espalda sin sonar. Desde aquí ves todavía el gran cielo azul afuera. El banco es ancho y suave.",
     "Te sientas despacio en el banco profundo tapizado con lana gris y sueltas los hombros contra el respaldo firme y silencioso. Desde este refugio tibio sigues viendo la gran nebulosa azul extendida al otro lado de la cubierta."
    ),
    (39,
     "Running an open palm across the textured slate-gray weave beside your thigh, you feel gentle warmth held inside thick wool. Neat heavy stitching borders every cushion edge with careful shipboard craftsmanship. Acoustic paneling along the walnut partition wraps your corner like a quiet wooden study room. No harsh metal chill touches your elbows anywhere in this nook.",
     None, None,
     "Your palm traces the warm stitched wool weave beside your thigh while walnut acoustic slats surround the corner like a quiet study.",
     "Pasas la mano por la lana gris tejida junto a ti. Costuras firmes cuidan cada borde del cojín grueso. Las paredes de madera dan calor al rincón pequeño. Ningún metal frío toca ahora tus brazos.",
     "Deslizas una palma sobre el tejido grueso de lana gris junto a tu pierna y sientes la calidez amable de sus costuras cuidadas. La madera de nogal rodea la esquina como un pequeño estudio silencioso sin ningún metal frío cerca."
    ),
    (40,
     "Right beside your right elbow sits a sleek matte-titanium tea console recessed flush inside the walnut wall. During the late-night watch, no bright touchscreens glare across its dark anodized face. Two subtle amber icons glow faintly etched into the brushed metal surface. Beside the spout rests a square cork tray holding three cream stoneware mugs.",
     None, None,
     "Beside your elbow sits a flush matte-titanium tea console with two dim amber icons and three cream stoneware mugs on a cork tray.",
     "Junto a tu codo está la consola oscura de metal. No tiene pantallas brillantes en esta hora tranquila. Solo dos señales doradas brillan muy bajas allí. Al lado esperan tres tazas blancas en una bandeja.",
     "Justo junto a tu codo derecho queda empotrada en el nogal una consola mate de titanio sin pantallas brillantes, solo con dos iconos ámbar muy tenues grabados en el metal. Al lado reposan tres tazas de gres crema sobre corcho."
    ),
    (41,
     "Reaching out slowly with your right hand, you lift one rounded cream mug from the warm shelf. Its smooth ceramic glaze carries comfortable weight against your fingers and open palm. Gentle pre-heating keeps the stoneware pleasantly warm without ever burning skin. You set the cream cup neatly onto the illuminated cork circle beneath the brushed spout.",
     "La taza es blanca y tibia.", "The cup is white and warm.",
     "You lift one pre-warmed cream stoneware mug and place its smooth rounded base gently onto the cork circle beneath the tea spout.",
     "Tomas una taza redonda del estante cercano. Su cerámica suave guarda un calor agradable en tu mano. La colocas con cuidado sobre el círculo de corcho. La taza es blanca y tibia.",
     "Alargas la mano despacio para recoger una de las tazas de gres crema precalentadas y sientes su peso equilibrado entre los dedos. La posas sin ruido sobre el círculo de corcho iluminado justo debajo de la boquilla metálica."
    ),
    (42,
     "Pressing the dim amber herbal icon lightly with one thumb, you wake the quiet internal brewer. Filtered shipboard water warms smoothly inside hidden coils without a loud rumble or hiss. Surrounding silence inside the walnut nook stays completely undisturbed by the gentle heat. A faint amber halo lights the cork tray beneath your cup.",
     None, None,
     "Pressing the dim amber herbal icon quietly heats purified water inside hidden coils without breaking the hushed silence of the walnut alcove.",
     "Tocas el punto ámbar en el metal liso y oscuro. Adentro se calienta el agua pura sin ruido alguno. El rincón de madera sigue en calma y silencio. Una luz suave ilumina la base debajo de la taza.",
     "Pulsas apenas con el pulgar el icono tenue de infusión y despiertas el calentador oculto tras el panel de nogal. El agua purificada toma temperatura sin zumbidos mientras un halo suave de luz ámbar ilumina el posavasos."
    ),
    (43,
     "Moments later, a slender golden stream pours quietly from the brushed metal nozzle over dried herbs. Hot water meets whole chamomile blossoms and crushed garden mint inside a fine mesh chamber. Only a soft rhythmic whisper rises inside the booth, gentle as steady rain on leaves. Pale amber tea fills the cream stoneware vessel smoothly toward the rim.",
     None, None,
     "A slender stream of hot water pours quietly over dried chamomile and garden mint, filling the cream stoneware cup like soft rain on leaves.",
     "Un hilo fino de agua cae sin prisa desde la consola. Cubre flores secas de manzanilla y hojas de menta. Suena apenas como lluvia suave sobre el cristal. El té dorado llena despacio la taza.",
     "Instantes después un hilo delgado de agua caliente cae en silencio sobre flores secas de manzanilla y hojas de menta molida. Solo suena un susurro parejo como lluvia suave mientras la infusión dorada llena casi toda la taza."
    ),
    (44,
     "When the slender stream tapers to one final quiet drop, curled ribbons of steam lift upward. They rise lazily toward the amber wall sconce, twist slowly through still air, and vanish cleanly. Leaning slightly closer, you breathe in sweet chamomile blossoms mixed with cool garden mint and dry lemon peel. Familiar Earth herbs smell comforting miles from home.",
     "El té huele a hierbas.", "The tea smells like herbs.",
     "Thin ribbons of fragrant steam curl lazily above the ceramic rim, carrying familiar Earth chamomile, mint, and lemon peel across the cozy booth.",
     "Hilos suaves de vapor suben hacia la lámpara dorada. Traen un olor conocido de manzanilla dulce y menta fresca. También queda un toque suave de limón seco. El té huele a hierbas.",
     "Cuando cae la última gota, delgadas espirales de vapor ascienden perezosas hacia el aplique ámbar antes de disolverse en el aire quieto. Te inclinas un poco para recibir el aroma terrestre de manzanilla, menta y piel seca de limón."
    ),
    (45,
     "Wrapping both open palms loosely around the handleless ceramic mug, you raise it gently off the tray. Dense stoneware clears the cork coaster silently without making a tap. Mild even heat spreads cleanly through thick glaze into your chilled fingertips and relaxed wrists. You hold the warm cup near your chest while watching steam curl lazily upward.",
     None, None,
     "Wrapping both palms around the handleless stoneware cup, you lift it silently as steady even warmth spreads smoothly into your fingers and wrists.",
     "Rodeas la taza con ambas palmas abiertas y la levantas suave. No hace ruido al salir de la bandeja de corcho. Un calor amable pasa por la cerámica hacia tus manos. Sostienes el vaso cerca del pecho.",
     "Envuelves con ambas palmas el cuerpo tibio de la taza sin asa y la levantas sin ruido del posavasos de corcho. Un calor uniforme atraviesa el esmalte grueso para templar tus dedos y muñecas mientras sube el vapor."
    ),
    (46,
     "Raising the rounded ceramic rim close beneath your chin, you let warm herbal vapor soften tired eyes. Fragrant steam brushes calmly over your cheeks without sharp spice or bitter black tea edges. Soft evening chamomile loosens every lingering knot behind your forehead naturally. Watching pale steam dissolve overhead slows your breathing down even further.",
     None, None,
     "Holding the warm rim beneath your chin lets soothing chamomile steam brush across your cheeks and soften tightness behind your forehead.",
     "Acerques el borde tibio cerca de tu cara en calma. El vapor suave toca tus mejillas con olor dulce y limpio. No hay té amargo ni especias fuertes esta noche. Tus ojos descansan mejor ahora.",
     "Acercas el borde redondeado bajo tu barbilla para que el vapor fragante acaricie tus mejillas en la luz cálida del aplique. Las flores suaves disuelven cualquier resto de cansancio detrás de los ojos mientras tu respiración baja otro punto."
    ),
    (47,
     "Glancing softly upward toward the brass-trimmed sconce above the walnut slats, you enjoy the low honey glow. Warm amber light washes evenly over your wool sleeves without throwing bright glare toward the window glass. Outside the sheltered wooden niche, cool blue nebula radiance still waits calmly across the deck. Two gentle kinds of twilight meet smoothly around you.",
     "La luz baja es amable.", "The low light is gentle.",
     "Overhead, the brass-trimmed walnut sconce washes your sleeves in warm honey glow that blends effortlessly with cool blue starlight outside the booth.",
     "Arriba sobre la madera cuelga la lámpara de tono miel. Ilumina tus mangas de lana sin molestar tus ojos. Más allá sigue brillando el cielo azul por la ventana. La luz baja es amable.",
     "Alzas la vista hacia el aplique con borde de latón sobre los listones de nogal y agradeces su tono miel pausado. La claridad cálida baña tus mangas sin deslumbrar la cubierta azul que aguarda al otro lado."
    ),
    (48,
     "You tilt the warm ceramic rim carefully against your lower lip for your first unhurried sip. Smooth golden tea carries gentle comforting heat across your tongue and down into your chest. Clean mint leaves a cool freshness behind the mild sweetness of meadow chamomile. Resting back into soft gray wool feels completely natural and earned tonight.",
     None, None,
     "Taking your first slow sip sends smooth golden chamomile warmth down into your chest while garden mint leaves a clean finish.",
     "Pruebas el primer sorbo lento de té dorado y tibio. El calor suave baja despacio y descansa en tu pecho. La menta fresca deja un sabor limpio y tranquilo. Todo tu cuerpo se relaja en el banco.",
     "Inclinas el borde liso contra tus labios para dar el primer sorbo lento de la infusión dorada. El calor limpio desciende hacia el pecho mientras la menta deja un rastro fresco tras la suavidad de la manzanilla."
    ),
    (49,
     "Resting the heavy mug lightly on your folded palms in your lap, you lean back into the wool corner. Every inch of your spine rests evenly supported along thick upholstered bolsters behind your jacket. From this sheltered walnut booth, the wide observation bay opens outward like a quiet darkened theater. Cosmic light glows calmly across empty curved glass ahead.",
     None, None,
     "Lowering the warm cup to your lap, you lean back against thick wool bolsters overlooking the darkened observation dome like a quiet theater.",
     "Bajas la taza tibia sobre tus manos en calma. Apoyas toda la espalda en los cojines altos de lana. Desde este rincón ves la sala oscura abierta hacia el cosmos. Todo descansa en orden y paz.",
     "Bajas la taza pesada sobre tus palmas en el regazo y apoyas toda la espalda contra el respaldo mullido de lana. Desde este rincón protegido la gran cubierta oscura se abre delante como un mirador silencioso frente a las estrellas."
    ),
    (50,
     "Listening closely inside the silent wooden niche, you notice the tea console end its brief rinse cycle. Silently, the small amber ring beneath the cork tray fades smoothly down into standby dusk. Not a single mechanical click breaks the hush across the booth. Even the faint murmur of distant shipboard stabilizers sounds like calm ocean swell.",
     "El sonido es muy tranquilo.", "The sound is very quiet.",
     "Inside the walnut panel, the tea console finishes silently and dims its amber halo while distant hull stabilizers murmur low like ocean swell.",
     "La consola oscura termina su ciclo sin un solo golpe. La pequeña luz ámbar en el corcho se apaga suave. Solo suena muy lejos el casco calmo del barco. El sonido es muy tranquilo.",
     "Dentro del panel de nogal la consola concluye un ciclo silencioso y atenúa su anillo ámbar sin producir ningún chasquido. Apenas llega el rumor constante de los estabilizadores lejanos parecido al murmullo manso del mar."
    ),
    (51,
     "Tracing one fingertip lightly along the smooth cream rim of the mug, you feel heat settle to cozy balance. Neither too hot for your lips nor lukewarm in cabin air, the infusion waits patiently between sips. You take another calm breath of sweet mint and cedar-warm air inside the wooden niche. No timetable pulls you back toward morning duties.",
     None, None,
     "Tracing the warm ceramic rim, you breathe sweet mint and cedar-warm air while unhurried tea rests comfortably between slow sips.",
     "Sigues con un dedo el borde liso de cerámica tibia. La bebida guarda el calor justo entre sorbos lentos. Respiras el aire limpio de madera cálida y hierbas dulces. Ninguna tarea espera ahora por ti.",
     "Recorres con un dedo el borde liso de gres mientras la infusión conserva el calor justo entre sorbos sin prisa. Respiras esa mezcla apacible de menta y madera tibia sin relojes que reclamen tu atención."
    ),
    (52,
     "Through the wide opening of the walnut alcove, cool blue nebula light brushes across the empty curved deck floor. Distant stars outside the dome hold steady without a shimmer or shift. You sit inside one warm pocket of timber and wool while endless midnight sky glides silently beyond glass. That quiet contrast softens every muscle along your neck.",
     None, None,
     "Through the alcove opening, cool blue nebula light touches the empty floor while warm walnut and wool cradle your shoulders comfortably.",
     "Por la abertura de madera ves la luz azul afuera. El suelo oscuro descansa limpio bajo las estrellas fijas. Adentro la lana suave y el nogal cuidan tus hombros. Tu cuello suelta toda carga.",
     "Por la abertura de la alcoba ves la claridad azulada deslizarse sobre el piso vacío mientras las estrellas lejanas permanecen inmóviles. El contraste entre el abrigo de nogal y lana y la amplitud fría exterior relaja tus hombros."
    ),
    (53,
     "Taking one more unhurried sip of golden chamomile before standing, you feel cozy warmth reach your fingertips. Holding the cup securely between both open hands, you rise smoothly off the silent slate wool cushion. Your warm alcove stays bright only with gentle amber lamp glow behind your jacket. Ahead near the front rail sits a wide dark leather lounge chair.",
     "La bebida da calor suave.", "The drink gives gentle warmth.",
     "After another soothing sip of chamomile, you rise slowly with the warm mug and look toward a wide leather viewing chair near the rail.",
     "Tomas otro sorbo calmo antes de ponerte de pie. La bebida da calor suave a tus manos y pecho. Sales despacio del rincón de madera tibia y lana. Adelante espera un sillón ancho.",
     "Das otro sorbo pausado de manzanilla y sientes su calor amable extenderse hasta las manos antes de incorporarte sin ruido del asiento de lana. A pocos pasos junto al ventanal aguarda un sillón ancho de cuero oscuro."
    ),
    (54,
     "Stepping cleanly back onto matte composite floor tiles, you carry the steaming ceramic cup effortlessly across the bay. Warm honey light from the walnut booth fades softly behind your left shoulder as blue starlight wraps your sleeves. The contoured dark leather chair sits angled straight toward the immense glowing cosmic cloud. Everything waits ready for long, effortless viewing.",
     None, None,
     "Crossing back onto matte deck tiles with your warm cup, you approach a wide padded leather viewing chair facing straight into the glowing nebula.",
     "Caminas otra vez sobre las losas oscuras del centro. Llevas la taza tibia con cuidado entre tus palmas. Dejas atrás la luz dorada del rincón pequeño. Adelante está el sillón frente a la nube.",
     "Vuelves a pisar las losas mate cargando la taza caliente entre ambas palmas mientras la claridad miel de la alcoba queda atrás. Delante te espera el sillón reclinable de cuero oscuro orientado directamente hacia el resplandor de la nebulosa."
    ),

    # ==================== ACT 4 (055-072) ====================
    # [IMAGE|08] at 055, TARGET at 056, 059, 062, 065, 068, 071
    (55,
     "You settle smoothly into the wide dark leather viewing chair positioned cleanly just inside the guardrail. Soft supple upholstery cushions your lower back while your eyes face the towering glass dome ahead. Setting your warm cream mug onto the flat armrest tray frees both open hands to rest. Across the wide window spreads the immense forty-light-year nebula.",
     None, None,
     "Settling into the padded leather chair behind the guardrail, you rest your warm tea mug on the armrest tray facing the forty-light-year nebula.",
     "Te acomodas en el sillón ancho de cuero oscuro. Dejas la taza tibia sobre el borde plano del brazo. Tus manos descansan sueltas y sin peso en paz. Delante brilla la nube grande tras el cristal.",
     "Te acomodas sin prisa en el sillón amplio de cuero oscuro situado detrás de la barandilla con la gran cúpula al frente. Al dejar la taza sobre la bandeja del reposabrazos tus manos quedan libres frente a la inmensa nebulosa."
    ),
    (56,
     "Resting your elbows lightly along the padded leather arms, you soften your focus toward the nebula center. Long luminous ribbons of pale silver sweep across upper cobalt folds like spun moonlight in deep space. Smooth curves extend for trillions of miles without frayed edges or glaring sparks. Tracing one patient metallic curve anchors your wandering gaze calmly.",
     "Una línea de plata brilla lejos.", "A line of silver shines far away.",
     "With elbows resting on soft leather, you trace luminous pale silver ribbons curving gracefully across deep cobalt cosmic mist across trillions of miles.",
     "Apoyas los codos sobre el cuero blando y tranquilo. Miras el centro azul oscuro de la nube inmensa. Una línea de plata brilla lejos por el cielo quieto. Esas curvas claras descansan tu vista.",
     "Apoyas los codos en el cuero mullido y aflojas la mirada hacia el corazón azul de la nube donde largas cintas plateadas cruzan la negrura como luz de luna hilada sin bordes ásperos ni destellos duros."
    ),
    (57,
     "Watching those delicate silver filaments stay poised over the bow reminds you again of cosmic scale. Even though ionized gas sweeps past newborn stars at miles every single second, forty light-years swallows motion completely. Over one peaceful midnight watch, not one silver wisp shifts visibly against background stars. Vast distance turns cosmic wind into motionless calm.",
     None, None,
     "Though ionized gas drifts miles every second, forty light-years of vast scale makes every silver filament look motionless across the midnight watch.",
     "Aunque el gas viaja lejos a gran velocidad, todo parece inmóvil. La distancia enorme de cuarenta años luz esconde el movimiento. Durante toda la noche los hilos claros siguen quietos. Nada cambia.",
     "Contemplas aquellas hebras plateadas comprendiendo de nuevo por qué parecen detenidas en el tiempo. Aunque el gas ionizado avanza muchos kilómetros por segundo, la anchura de cuarenta años luz vuelve imperceptible cualquier desplazamiento durante tu vela nocturna."
    ),
    (58,
     "Following one translucent silver veil gently downward, you watch it curl beside pockets of rich midnight indigo. Instead of ending abruptly against sharp borders, pale mist dissolves seamlessly into darker cosmic dust. No harsh spotlight illuminates the view from behind the glass. Your clenched jaw loosens naturally while eyes move slowly from left to right.",
     None, None,
     "Tracing a translucent silver veil downward beside deep indigo shadows, you watch mist dissolve seamlessly while your jaw softens effortlessly.",
     "Sigues un velo fino de plata hacia las sombras oscuras. La niebla clara se mezcla suave con el azul profundo. No hay bordes duros ni luces molestas afuera. Tu mandíbula suelta la tensión despacio.",
     "Deslizas la mirada por un velo translúcido de plata hasta verlo fundirse sin cortes bruscos con bolsas de índigo profundo. Sin reflectores ni contrastes ásperos, tu mandíbula se afloja con naturalidad de un extremo al otro."
    ),
    (59,
     "Along the western flank of the cosmic cloud, tiny clusters of hidden newborn stars warm dense mineral dust. Their soft radiance tints surrounding ridges in gentle honey, pale ochre, and warm evening gold. Cool silver mist and warm amber dust sit balanced side by side across the tall dome. Taking in that mild warmth deepens every quiet breath.",
     "Hay polvo de oro en la nube.", "There is gold dust in the cloud.",
     "Along the western flank, hidden newborn stars warm dense mineral dust into gentle honey and evening gold beside cool silver mist.",
     "Al lado oeste brillan pequeñas estrellas nuevas escondidas dentro. Dan un tono de miel y luz cálida al gas. Hay polvo de oro en la nube junto a los tonos fríos de plata.",
     "En el flanco occidental de la nube, cúmulos ocultos de estrellas recién nacidas iluminan desde dentro crestas densas de polvo mineral tiñéndolas de miel, ocre y oro suave en equilibrio perfecto con los velos plateados."
    ),
    (60,
     "Lower near the center of the clear glass wall, cobalt tones soften gently into hazy lavender and indigo. Those subtle shades blend with quiet patience across enormous silent light-years beyond the hull. Nothing flickers rapidly enough for tired eyelids to follow or measure tonight. Even soft reflections along the black leather chair stay hushed and low.",
     None, None,
     "Lower across the window, cobalt blends slowly into hazy lavender and soft indigo with unhurried patience across silent light-years.",
     "Más abajo en el centro el azul fuerte baja a tono suave. Pasa sin prisa por violetas pálidos hacia la noche oscura. Nada se mueve rápido ante tus ojos cansados. Todo queda muy sereno.",
     "Más abajo junto al centro del gran cristal, el azul cobalto se diluye con calma en lavanda nebuloso e índigo pálido. Ningún cambio ocurre con prisa a lo largo de esos años luz mientras incluso el cuero del sillón apaga sus reflejos."
    ),
    (61,
     "Studying those golden amber ridges more closely, you spot pinpoints of young starlight tucked deep inside. They glow mildly like tiny hearth coals sleeping beneath warm gray ash. None of them flare brightly or strain your eyes through triple-layered composite glass. Each gentle amber ember rests calm enough to hold your gaze without blinking.",
     None, None,
     "Deep inside the golden ridges, newborn stars glow like quiet hearth coals under soft ash, gentle enough to view through triple glass without strain.",
     "Dentro de las franjas doradas arden luces muy pequeñas y suaves. Parecen brasas calmas bajo una capa ligera de ceniza. Ninguna molesta la vista tras el cristal claro. Descansas mirando ese brillo manso.",
     "En lo hondo de aquellas crestas doradas descubres puntitos de estrellas jóvenes que lucen con la mansedumbre de brasas bajo ceniza tibia. A través del cristal triple ninguna hiere la vista y permiten descansar la mirada."
    ),
    (62,
     "Letting your eyes unfocus just slightly, you take in the whole curved celestial canvas as one painting. Cobalt blue, cool silver, and pale evening gold mingle effortlessly from left to right across the bow. The vast nebula feels neither too close nor impossibly distant in dark space. Floating peacefully outside, it matches the calm rhythm of your chest.",
     "El espacio guarda calma.", "Space keeps calm.",
     "Relaxing your focus slightly blends cobalt, silver, and evening gold into one harmonious canvas moving in step with your slow breathing.",
     "Dejas descansar tu vista sobre todo el cuadro amplio afuera. Azul, plata y oro quedan juntos con gran armonía. La nube entera acompaña el ritmo lento de tu pecho. El espacio guarda calma.",
     "Relajas apenas el enfoque para abarcar todo el lienzo celeste de extremo a extremo como una sola pintura tranquila. El azul, la plata y el oro pálido respiran al mismo compás sereno que tu propio pecho."
    ),
    (63,
     "Near the lower right arc of the glass window, your gaze discovers a crisp rounded silhouette. A quiet planetary world rests poised against the faintest haze of silver cosmic dust. Unlike glowing diffuse nebula clouds behind it, this distant sphere holds one razor-clean curved edge. Pale light hugs its frosted hemisphere like moonlight on snow.",
     None, None,
     "Near the lower right glass curve, a distant spherical planet holds one crisp frosted crescent edge against hazy silver cosmic dust.",
     "Hacia el lado bajo de la ventana ves un mundo redondo. Tiene un borde limpio frente a la niebla pálida de atrás. Una luz fría toca apenas una mitad de su esfera. Todo cuelga en paz.",
     "Hacia la curva inferior del cristal distingues la silueta nítida de un planeta esférico suspendido ante la bruma plateada. A diferencia de los gases difusos del fondo, este mundo muestra un perfil definido bañado en luz pálida."
    ),
    (64,
     "Looking closely around the quiet equator of that distant sphere, you see slender luminous rings hanging motionless. Made of ninety-nine percent pure water ice grains, the broad rings stretch tens of thousands of miles across space. Yet from top face to bottom edge, the entire icy sheet measures barely thirty feet thick, kept razor-flat by calm gravity and tiny shepherd moons.",
     None, None,
     "Slender rings made of ninety-nine percent pure water ice stretch thousands of miles around the planet while measuring barely thirty feet thick.",
     "Alrededor del planeta giran anillos finos casi todos de hielo puro. Miden miles de kilómetros de ancho sobre el espacio negro. Pero su espesor real es de apenas unos metros bajos. Flotan muy planos.",
     "Alrededor del ecuador de aquel planeta lejano cuelgan anillos luminosos formados casi en su totalidad por hielo puro de agua. Aunque abarcan decenas de miles de kilómetros de anchura, apenas miden nueve metros de espesor gracias al equilibrio gravitatorio."
    ),
    (65,
     "Behind the sunlit frosted crescent and thirty-foot-thin ice rings stretches a deep unbroken shadow band. Both icy globe and ink-blue night side hang effortlessly inside empty cold darkness. Watching another serene world sleep inside its delicate rings makes this warm leather chair feel wonderfully safe. Distance turns immense geometry into pure quiet beauty.",
     "Un planeta lejano flota allí. Su sombra es ancha y oscura.", "A distant planet floats there. Its shadow is wide and dark.",
     "Behind the sunlit crescent and razor-thin water-ice rings stretches deep planetary shadow, hanging calmly inside cold darkness beside the ship.",
     "Detrás del borde blanco del planeta cae una sombra muy honda. El hielo y la noche oscura flotan juntos en silencio. Mirar otro mundo lejano vuelve más tibio este sillón. Un planeta lejano flota allí. Su sombra es ancha y oscura.",
     "Detrás de la media luna helada y de los anillos delgadísimos se extiende una franja continua de sombra azul tinta. Ver aquel mundo sereno suspendido en el vacío vuelve aún más acogedor el abrigo de este sillón oscuro."
    ),
    (66,
     "Along the bright curved edge of that distant world, a hairline arc of pale mist catches starlight before night. You imagine frozen canyons and silent pale ice plains turning lazily beneath those ninety-nine-percent ice rings. Nothing hurries on that quiet outer globe turning once every long hour. Simply watching it rest helps your shoulders sink even lower.",
     None, None,
     "A hairline sliver of pale mist catches starlight along the planet's sunlit arc while silent ice plains turn smoothly beneath delicate rings.",
     "En el borde claro brilla apenas una línea fina de niebla. Abajo hay valles helados y llanuras quietas bajo los anillos. Nada corre sobre ese mundo lejano que gira lento. Tus hombros bajan más ahora.",
     "Sobre el contorno luminoso del planeta una brizna pálida de neblina recoge la luz estelar antes de perderse en la cara nocturna. Imaginas llanuras heladas girando en silencio bajo los anillos mientras tus hombros descansan más hondo."
    ),
    (67,
     "Reaching down calmly to the flat leather armrest tray, you lift your cream tea mug smoothly once again. Bringing the smooth rim up to your resting lips takes almost zero effort from your shoulder. The golden herbal tea has cooled to a mild, ideal warmth along your tongue. Setting the cup gently back down, your gaze returns smoothly to the rings.",
     None, None,
     "You lift your ceramic tea mug from the armrest tray for a mild lukewarm sip before returning the cup quietly while watching the ringed world.",
     "Tomas otra vez la taza blanca de la bandeja plana. Pruebas un sorbo suave ahora que el té está tibio. La manzanilla pasa dulce y amable por tu boca. Vuelves a mirar los anillos claros.",
     "Bajas la mano hacia la bandeja del reposabrazos para dar otro sorbo tranquilo a la taza de manzanilla ahora templada a una calidez ideal. Al devolver el gres crema a su sitio tus ojos vuelven sin esfuerzo hacia el planeta anillado."
    ),
    (68,
     "Breathing slowly inward through your nose, you feel clean filtered cabin air circulate past your cheeks. Hidden dome vents balance mild twenty-one-degree air at sea-level pressure so triple-pane glass never cools your forehead. One final lazy wisp of chamomile aroma joins the fresh oxygen smoothly. Every rib expands calmly without effort in the quiet darkened bay.",
     "El aire aquí es limpio y fresco.", "The air here is clean and fresh.",
     "Balanced twenty-one degree sea-level cabin air flows smoothly past your cheeks with faint chamomile scent as your ribs expand easily.",
     "Respiras despacio dentro del sillón cómodo y bajo. El aire equilibrado cuida tu piel sin frío ni pesadez. Un poco de aroma dulce de manzanilla sigue cerca. El aire aquí es limpio y fresco.",
     "Inhalas despacio por la nariz y notas el aire equilibrado a veintiún grados y presión terrestre circulando con suavidad junto a tus mejillas. Un último rastro de manzanilla se funde con el oxígeno limpio mientras tu pecho sube sin esfuerzo."
    ),
    (69,
     "Across the bare skin of your open wrists, that gentle circulation feels softer than summer dusk air. Not a single cool draft leaks past the fourteen-centimeter fused-silica barrier separating warm lounge from cosmic frost. Even tiny dust motes hang completely absent inside the pure filtered room. Calm indoor air surrounds your chair like still water in a cove.",
     None, None,
     "Mild circulation moves softly across your open wrists while fourteen-centimeter silica glass keeps cosmic frost sealed away like still cove water.",
     "El aire tibio toca tus muñecas abiertas con suavidad. Ningún frío pasa por el cristal grueso hacia la sala. Todo el ambiente alrededor es limpio y puro. El cuarto parece agua quieta en calma.",
     "Sobre la piel desnuda de tus muñecas el aire circula tan suave como la brisa de un atardecer quieto. Ninguna corriente helada atraviesa la barrera de catorce centímetros de sílice mientras el recinto conserva la paz de una ensenada mansa."
    ),
    (70,
     "Beyond the curved barrier, blue cosmic mist, pale gold ridges, and razor-thin water-ice rings hold timeless balance. Every vivid color outside looks completely paused, no faster than a shadow crossing noon stone. Although the starship cruises steadily through deep dark sky, motion vanishes into endless stillness. Your shoulders sink warmly into leather while everything outside stays poised.",
     None, None,
     "Beyond the glass, blue mist, gold ridges, and thin water-ice rings remain poised like noon stone shadows while starship motion melts into stillness.",
     "Afuera siguen quietos el polvo azul, el oro y los anillos de hielo. Nada parece cambiar de sitio en el cielo oscuro. Aunque la nave avanza firme, todo parece detenido. Tu espalda descansa segura.",
     "Más allá del cristal curvo, la niebla azul, las vetas doradas y los anillos finos de hielo mantienen un equilibrio inmóvil como sombra sobre piedra. Aunque la nave avanza firme, todo movimiento se disuelve en quietud absoluta."
    ),
    (71,
     "Watching cerulean, silver, and pale ochre tones melt effortlessly together, you let every small thought drift away. Not a single sudden star spark or harsh console beam breaks the gentle harmony across the glass. Each calm shade blends smoothly into the next like dusk paint across silk. Everything across the wide window rests completely peaceful.",
     "Los colores flotan en silencio.", "The colors float in silence.",
     "Cerulean, silver, and pale ochre tones blend smoothly like silk paint across the glass without a single harsh spark to stir your thoughts.",
     "Tonos azules, plata y oro suave se unen con paciencia afuera. Ninguna luz dura corta la vista tranquila en el vidrio. Cada sombra suave entra en la siguiente con paz. Los colores flotan en silencio.",
     "Contemplas el cerúleo, la plata y el ocre pálido mezclarse con paciencia sobre el cristal sin un solo destello molesto. Cada tonalidad cede suavemente paso a la siguiente como pintura nocturna sobre seda en reposo."
    ),
    (72,
     "Leaning your head comfortably back against the contoured leather bolster, you exhale in one long unhurried sigh. Soft upholstery cradles your neck and shoulders smoothly while faint amber deck beacons begin dimming down. Far aft, frosted corridor doors remain sealed against the dark watch. Every signal across the quiet bay prepares gently for deeper midnight sleep.",
     None, None,
     "Resting your head back against the contoured leather headrest, you exhale slowly as distant amber deck beacons begin dimming for midnight.",
     "Apoyas la cabeza atrás sobre el cuero blando y cómodo. Sueltas un suspiro largo y muy suave. Atrás empiezan a bajar las luces bajas del suelo. Todo en la nave entra en descanso hondo.",
     "Apoyas por fin la nuca contra el cabezal moldeado de cuero y exhalas despacio mientras las balizas bajas de la cubierta empiezan a atenuarse hacia el turno profundo. Toda la sala se prepara con suavidad para la medianoche."
    ),
]

# Build ACT_5 from tail backup (073..090), adding TARGET at 078 ("El sensor verde queda muy bajo.") & shifting 079 TARGET -> 080 so cadence is [75, 78, 80, 83, 86, 89]
act5_en = {sid: [x[2] for x in tail[str(sid)] if x[0] == "NARRATOR_NATIVE_en"][0] for sid in range(73, 91)}
# Ground 080 EN with explicit "dark observation deck" so [080] "La cubierta oscura queda serena." or "La cubierta queda oscura." matches cleanly
act5_en[80] = "Without bright glare from overhead ceiling panels, the great forward viewport makes the dark observation deck feel twice as vast. Stars that looked faint ten minutes ago now shine clearly around the nebula's dark borders. Soft indigo edges frame those distant pinpricks cleanly across the dome. Your pupils open effortlessly in the dusk, keeping your forehead smooth."

act5_targets = {
    75: ("La taza está casi vacía.", "The cup is almost empty."),
    78: ("El sensor verde queda muy bajo.", "The green sensor stays very low."),
    80: ("La cubierta queda oscura.", "The deck grows dark."),
    83: ("El aire corre despacio.", "The air moves slowly."),
    86: ("La nave sigue su camino lento.", "The ship keeps its slow course."),
    89: ("El cristal deja el frío afuera.", "The glass keeps the cold outside."),
}

# Fix 238/240 RECALL & 400/402/404 PLOT_TARGET for 078 and 080 in ACT_5
recall5_overrides = {
    240: (
        "Behind smoked acrylic on the port bulkhead, that lone green sensor dot dims down to a tiny pine-needle point. Every technical locker stays latched in shadow.",
        "Junto a la pared izquierda brilla un sensor verde muy bajo. Su luz pequeña casi se apaga tras el vidrio oscuro. Todos los armarios siguen cerrados en silencio. La sala entera entra en sombra.",
    ),
    242: (
        "Without ceiling panel glare, the dark observation deck feels twice as vast as faint stars grow crisp around the nebula. Soft indigo edges soothe your eyes.",
        "Sin luces altas, la cubierta queda oscura y parece más grande. Estrellas antes débiles brillan ahora limpias en el cielo. Bordes suaves rodean cada punto claro. Tus ojos descansan sin esfuerzo en calma.",
    ),
}
plot5_overrides = {
    402: "Cerca del mamparo izquierdo, aquel único punto verde de sensor baja detrás del cristal ahumado hasta quedar como una aguja diminuta en calma nocturna. Cada armario técnico permanece sellado mientras toda la sala se funde en sombra azul.",
    404: "Sin ningún resplandor del techo, la cubierta queda oscura y parece duplicar su amplitud mientras estrellas antes tenues brillan ahora nítidas alrededor de la nebulosa. Unos bordes índigo suaves enmarcan cada punto luminoso para relajar tus ojos.",
}

# Write full script.md
out = []
out.append("# EPISODE: EP01_observation_deck_nebula")
out.append("# TARGET_LANG: es")
out.append("# NATIVE_LANG: en")
out.append("# BRIEF: Ночная обзорная палуба исследовательского звездолёта перед туманностью шириной 40 световых лет: переход по матовому титановому коридору мимо тихого вахтенного астрогатора за консолью, тройное композитное стекло в 14 см при -270°C без инея и немерцающие звёзды в вакууме, ниша из ореха с травяным чаем, ледяные кольца планеты толщиной всего 9 метров, приглушение света палубы, откидное кресло под тёплым пледом и спокойный сон под далёкими звёздами. Слова: nave, cristal, espacio, nube, color, azul, plata, oro, planeta, metal, suelo, paso, aire, sonido, paz, sombra, banco, taza, té, frío, lento, oscuro, nebulosa, galaxia, millón.")
out.append("# Оценка хронометража: акты ~95–110 мин, всего речь ~330–360 мин. Остаток до 600 мин — тихий фон на сборке.")
out.append("")

# Hook + ACT_1..4
ACT_TITLES = {
    1: "ACT_1_THE_AIRLOCK_CORRIDOR",
    2: "ACT_2_THE_WIDE_VIEWPORT",
    3: "ACT_3_THE_TEA_ALCOVE",
    4: "ACT_4_THE_DRIFTING_DUST",
    5: "ACT_5_THE_DIMMED_DECK",
    6: "ACT_6_THE_RECLINED_LOUNGE",
    7: "ACT_7_RINGED_PLANET_AND_STARFIELD",
    8: "ACT_8_MIDNIGHT_DOME_STILLNESS",
    9: "ACT_9_DEEP_ORBITAL_SLUMBER",
}

IMG_STARTS = {
    1: 1, 7: 2, 13: 3, 19: 4, 25: 5, 31: 6,
    37: 7, 55: 8, 73: 9, 91: 10, 109: 11, 127: 12,
}

scenes_map = {s[0]: s for s in SCENES_1_4}

for act in range(1, 10):
    out.append(f"## BLOCK: {ACT_TITLES[act]}")
    if act == 1:
        for stype, spd, txt in HOOK_000:
            out.append(f"[000|{stype}|{spd:.2f}] {txt}")
            out.append("[PAUSE|1.5]")
    start_id = (act - 1) * 18 + 1
    end_id = act * 18
    en_spd = 0.85 if act <= 3 else (0.82 if act <= 6 else 0.80)
    es_spd = 0.78 if act <= 3 else 0.75
    end_pause = "1.5" if act <= 6 else "2.0"

    for sid in range(start_id, end_id + 1):
        if sid in IMG_STARTS:
            img_num = IMG_STARTS[sid]
            out.append(f"[IMAGE|{img_num:02d}] {IMAGES[img_num]}")
        if act <= 4:
            _, en_txt, tgt_es, tgt_tr, _, _, _ = scenes_map[sid]
            out.append(f"[{sid:03d}|NARRATOR_NATIVE_en|{en_spd:.2f}] {en_txt}")
            out.append("[PAUSE|1.5]")
            if tgt_es:
                out.append(f"[{sid:03d}|NARRATOR_TARGET_es|{es_spd:.2f}] {tgt_es}")
                out.append("[PAUSE|1.5]")
                out.append(f"[{sid:03d}|NARRATOR_NATIVE_en_translate|{en_spd:.2f}] {tgt_tr}")
                out.append(f"[PAUSE|{end_pause}]")
        elif act == 5:
            out.append(f"[{sid:03d}|NARRATOR_NATIVE_en|{en_spd:.2f}] {act5_en[sid]}")
            out.append("[PAUSE|1.5]")
            if sid in act5_targets:
                es_t, tr_t = act5_targets[sid]
                out.append(f"[{sid:03d}|NARRATOR_TARGET_es|{es_spd:.2f}] {es_t}")
                out.append("[PAUSE|1.5]")
                out.append(f"[{sid:03d}|NARRATOR_NATIVE_en_translate|{en_spd:.2f}] {tr_t}")
                out.append("[PAUSE|1.5]")
        else:
            slots = tail[str(sid)]
            for idx_s, (stype, spd, txt) in enumerate(slots):
                out.append(f"[{sid:03d}|{stype}|{spd:.2f}] {txt}")
                if idx_s == len(slots) - 1 and len(slots) > 1 and act >= 7:
                    out.append("[PAUSE|2.0]")
                else:
                    out.append("[PAUSE|1.5]")
    out.append("")

# RECALL_1..3 (163..324)
for r_idx in range(1, 4):
    out.append(f"## BLOCK: RECALL_{r_idx}")
    s_start = (r_idx - 1) * 54 + 1
    s_end = r_idx * 54
    for scene_id in range(s_start, s_end + 1):
        rid = scene_id + 162
        if scene_id in IMG_STARTS:
            img_num = IMG_STARTS[scene_id]
            out.append(f"[IMAGE|{img_num:02d}] {IMAGES[img_num]}")
        if scene_id <= 72:
            _, _, _, _, rec_en, rec_es, _ = scenes_map[scene_id]
        elif scene_id <= 90 and rid in recall5_overrides:
            rec_en, rec_es = recall5_overrides[rid]
        else:
            slots = tail[str(rid)]
            rec_en = slots[0][2]
            rec_es = slots[1][2]
            if rid == 292:
                rec_es = rec_es.replace("Nadie se sienta en la sala", "Nadie ocupa un sitio en la sala")
        out.append(f"[{rid:03d}|NARRATOR_NATIVE_en|0.80] {rec_en}")
        out.append("[PAUSE|2.0]")
        out.append(f"[{rid:03d}|NARRATOR_TARGET_es|0.75] {rec_es}")
        out.append("[PAUSE|2.0]")
        out.append(f"[{rid:03d}|NARRATOR_TARGET_es_repeat|0.70] {rec_es}")
        out.append("[PAUSE|4.0]")
    out.append("")

# PLOT_TARGET_1..3 (325..486)
for p_idx in range(1, 4):
    out.append(f"## BLOCK: PLOT_TARGET_{p_idx}")
    s_start = (p_idx - 1) * 54 + 1
    s_end = p_idx * 54
    for scene_id in range(s_start, s_end + 1):
        pid = scene_id + 324
        if scene_id in IMG_STARTS:
            img_num = IMG_STARTS[scene_id]
            out.append(f"[IMAGE|{img_num:02d}] {IMAGES[img_num]}")
        if scene_id <= 72:
            _, _, _, _, _, _, plot_es = scenes_map[scene_id]
        elif scene_id <= 90 and pid in plot5_overrides:
            plot_es = plot5_overrides[pid]
        else:
            plot_es = tail[str(pid)][0][2]
            if pid == 449:
                plot_es = plot_es.replace("dejas que todo el horizonte cósmico se abra amplio ante ti", "todo el horizonte cósmico se abre amplio ante ti")
        out.append(f"[{pid:03d}|NARRATOR_TARGET_es|0.75] {plot_es}")
        out.append("[PAUSE|2.5]")
    out.append("")

out.append("## PLAYLIST_SEQUENCE")
out.append("PLAY: ACT_1_THE_AIRLOCK_CORRIDOR, ACT_2_THE_WIDE_VIEWPORT, ACT_3_THE_TEA_ALCOVE (mode=full, repeat=1)")
out.append("PLAY: ACT_4_THE_DRIFTING_DUST, ACT_5_THE_DIMMED_DECK, ACT_6_THE_RECLINED_LOUNGE (mode=full, repeat=1)")
out.append("PLAY: ACT_7_RINGED_PLANET_AND_STARFIELD, ACT_8_MIDNIGHT_DOME_STILLNESS, ACT_9_DEEP_ORBITAL_SLUMBER (mode=full, repeat=1)")
out.append("PLAY: RECALL_1, RECALL_2, RECALL_3 (mode=full, repeat=1)")
out.append("PLAY: PLOT_TARGET_1, PLOT_TARGET_2, PLOT_TARGET_3 (mode=full, speed_mult=0.82, repeat=1)")
out.append("")

(ep_dir / "script.md").write_text("\n".join(out), encoding="utf-8")
print("Wrote", len(out), "lines to script.md")
