---
description: Генерация эпизодов isekai/historical sleep language. Применять, когда просят создать эпизод для шаблона template_isekai_sleep или канала с TARGET_LANG и разметкой PLAYLIST_SEQUENCE.
alwaysApply: false
globs: ["templates/template_isekai_sleep/**", "channels/**"]
---

# Sleep language: писатель эпизодов

Команда: «Создай эпизод EP02 для канала X [для плейлиста Y]».

Повествование строго от второго лица («ты»). Погружение в место: свет, звук, запах, шаг. Без длинных диалогов и извинений за язык. Разрешены: исторические личности (если они попадают в сюжет), персонажи (если это фэнтези-сеттинг) и местные жители (если их спокойные действия описывают быт тех времён). Зрителю вопросов не задавать. Без «suddenly» / «вдруг», без хоррора, без медицинских обещаний про сон.

## Границы

- Только каналы из `template_isekai_sleep` (`channel_config.md`: `TARGET_LANG`, `NATIVE_LANG`, `BASE_STYLE_PROMPT`).
- Не для `channel_02_sleep_history` и другой прозы. Старый `script.md` не конвертировать, пока пользователь прямо не попросил этот формат.
- Озвучку, картинки и сборку видео не запускать без отдельной команды.

## Подготовка

Имя плейлиста — точная строка из запроса или `playlists.json`. **Производство (озвучка, сборка): только `script.md` и `audio_cache/` эпизода.** `channel.db` в пайплайне **не используем** (legacy; опционально `db_manager.py` для реестра).

1. Прочитай `channel_config.md`. `TARGET_LANG` и `NATIVE_LANG` только оттуда.
2. Прочитай `series_bible.md` плейлиста, `# BRIEF:` эпизода, `backlog.csv`, `published.csv` и соседние `script.md`. ID совпадает с бэклогом.
3. Дедуп между эпизодами: по соседним `script.md` (или опционально `python scripts/db_manager.py check …`). Целевая фраза не копирует уже опубликованную в плейлисте; новое слово — один раз на канал по смыслу.
4. Папка: `channels/<X>/playlists/<PLAYLIST_FOLDER>/episodes/<ID>_<slug>/`. `<PLAYLIST_FOLDER>` = `{id}_{slug}` из `playlists.json`. Slug латиницей через `_`.
5. **Мастер-словарь канала (`vocab_master_a1_b2.csv`):** если в папке канала есть `vocab_master_a1_b2.csv`, прочитай его перед написанием или обновлением эпизода. Выбирай слова со `Status=todo`, у которых `Suggested_Playlists` подходит к текущему плейлисту (например, `S07` или `all`), в порядке приоритета `A1 → A2 → B1/B2`. Все слова, которые естественно ложатся в сцены эпизода, включай в `# BRIEF: Слова:` и `NARRATOR_TARGET` (не нарушая Presente de Indicativo и грамматику A1), чтобы как можно быстрее закрыть весь список.

## Обязательная редактура и QA перед сдачей

После того как `script.md` полностью написан (три части: `ACT_1`–`ACT_9`, `RECALL_1`–`RECALL_3`, `PLOT_TARGET_1`–`PLOT_TARGET_3` и `PLAYLIST_SEQUENCE`), модель обязана провести внутренний аудит как **строгий носитель американского английского** и **преподаватель испанского A1**.

### Что проверить

1. **`NARRATOR_NATIVE` (EN):** убрать канцеляризмы, «ИИ-метафоры», соседние повторы одного слова, неестественные обороты. Тон — плавная убаюкивающая аудиокнига, второе лицо, без «suddenly» и длинных диалогов; имена допустимы для исторических личностей (если попадают в сюжет) и персонажей в фэнтези-сеттинге, а местные жители — когда их тихие действия описывают быт тех времён. **Пунктуация для TTS:** не ставить двоеточия `:` и точки с запятой `;` внутри реплик (перечисления и пояснения разбивать точкой на два простых предложения). **Запрещены дублирующие «хвосты»:** последнее предложение связки не повторяет смысл предыдущего теми же или другими словами (анти-паттерн: *«…and you are only here to hear the last step, and you are only here to hear that last step»*). Каждое предложение двигает ощущение или образ **вперёд**, а не перефразирует конец абзаца. **Построчно:** по всем сюжетным связкам `001`–`162` сверяй предпоследнее и последнее предложение каждой реплики `NARRATOR_NATIVE` (смысл и общие корни); дубли — переписать концовку.
2. **`NARRATOR_TARGET` (ES, A1):** грамматика, **только Presente de Indicativo**, короткие фразы в актах; в `RECALL` — строго **4–5 простых предложений, 25–40 слов** (если EN короткий, 25–30 слов — норма; **не раздувать** за счёт выдуманных деталей, но и при правках **не сжимать** до 3 предложений — делить существующие смыслы EN-строки 1:1). В `PLOT_TARGET_1`–`PLOT_TARGET_3` (`325`–`486`) — нейтральный плавный пересказ 1:1 сцены акта-пары `001`–`162` без копирования коротких вставок. В **RECALL** и **PLOT_TARGET** запрещено дописывать филлеры и оценки без опоры на EN (*«Todo está tranquilo»*, *«Todo descansa contigo»*, *«Permanece fuera de la puerta»*, *«y firme»*, *«el brillo es pequeño»*, лишнее наречие *«siempre»*). **Временна́я ловушка:** даже если в EN-описании воспоминания звучит Past (*pointed*, *carved*, *climbed*), в испанском **строго Presente** (*`apuntan`*, *`ves`*, *`subes`* — никогда *`apuntaban`*, *`tallaron`*, *`subiste`*). **Анти-калька и точность:** пространственное *outside* переводить нейтрально как *`de afuera`* / *`exterior`* (не *`la lluvia fuera`*, *`la lluvia de fuera`* или *`los bordes de fuera`*); не калькировать английские идиомы дословно (не *`tu mirada camina`*, *`dejas mirar tus ojos`*, *`dejas cerrar`*, *`calman el metal`*, *`calla salvo en calma`*, а естественные *`tu mirada pasa`*, *`miras con calma`*, *`cierras`*, *`detienen/sostienen suave`*, *`se apaga lejos`*); не путать *blank* («чистая/пустая страница» → *`limpia`* / *`sin escribir`*, не *`blanca`*), *evening/night* (→ *`noche`*, не *`tarde`*) и не обезличивать приборы (*`compás`*, *`disco pintado`*, не *`pieza curva`* / *`papel`*). **Ясность A1:** избегать грамматически верной, но сбивающей новичков конструкции *`toda el agua`* (заменять на *`el agua oscura`* или *`todo el río`*); не начинать каждое предложение с *«Tú»* — местоимение *tú* не чаще **1 раза на 4–5 предложений**, только для акцента; иначе глагол без местоимения (*«Estás bajo la lluvia»*, *«Miras el agua»*). **Стоп-лист грамматики и TTS:** нет прошедшего времени (окончания *-ó*, *-aste*, *-í*, *-ieron*, *-aba*, *-ía* и т.п.); **запрещён любой Subjuntivo** — как прошедший (*-iera*, *-iese*, *-ara*, *-ase*, обороты *«como si …»*), так и настоящий после союзов (*«para que + subj.»*, *«antes de que»*, *«sin que»* — заменять на два простых предложения через *`y`* или *`para + infinitivo`*); без двоеточий `:` и `;` внутри реплик; **обязательны** графические ударения там, где TTS без них ломает ударение (*`escalón`*, *`está`*, *`aquí`*, *`más`* и аналогичные). **Покрытие словаря:** все ключевые слова из строки `Слова:` в `# BRIEF:` должны **звучать в `NARRATOR_TARGET` хотя бы один раз в `ACT_1`–`ACT_9`**, не откладывать их только в `RECALL`.
3. **`_translate`:** после каждой целевой реплики в `ACT_1`–`ACT_9` есть `NARRATOR_NATIVE_<язык>_translate` с тем же ID; перевод точный, без лишнего. Темп `_translate` = темп `NARRATOR_NATIVE` той же фазы акта (см. «Четыре фазы»).
4. **Структура:** `ACT_1`–`ACT_9` — по **18 связок** на акт (всего **162** сцены, ~90–110 мин актовой части; в `ACT_1` дополнительно хук `000`); `RECALL_1`–`RECALL_3` — по **54 связки** (ID `163`–`324`, всего 162); `PLOT_TARGET_1`–`PLOT_TARGET_3` — по **54 связки** (ID `325`–`486`, темп `0.75`, пауза `[PAUSE|2.5]`). ID строго возрастают; в актах 1–3 — **3–4** вставки `TARGET` на акт, в актах 4–9 — **5–6**; метки `[IMAGE|XX]` стоят во всех трёх проходах (`ACT`, `RECALL`, `PLOT_TARGET`), при этом **в первых 3 актах (`ACT_1`–`ACT_3`) — около 6 изображений** (~2 на акт), а далее в `ACT_4`–`ACT_9` — по 1 на акт (всего около 12 кадров). Темпы, паузы (в хуке `000` и `ACT_1`–`ACT_6` не длиннее `[PAUSE|1.5]`, в `ACT_7`–`ACT_9` не длиннее `[PAUSE|2.0]`) и `PLAYLIST_SEQUENCE` — как в «Четыре фазы».
5. **`# BRIEF:`** в шапке совпадает с сюжетом; в `metadata.md` упоминать только тех персонажей, исторических личностей или местных жителей, которые реально присутствуют в сценарии.
6. **Обновление `vocab_master_a1_b2.csv`:** после завершения или правки `script.md` обнови в `channels/<X>/vocab_master_a1_b2.csv` поля `Status` (`todo` → `covered`), `Playlist_IDs`, `Episode_IDs` и `Occurrences` по строкам `NARRATOR_TARGET_*` (без `_repeat`) всех готовых эпизодов канала, чтобы прогресс покрытия оставался актуальным.

### Отчёт пользователю

По итогам QA **обязательно** короткий отчёт **на русском**: сколько связок проверено (`162 сюжет + 162 recall + 162 plot_target`), что исправлено (пример: рассинхрон EN/ES в связке `060`, двоеточия для TTS, субхунтив в `476`, повтор «gentle», устаревший формат у другого эпизода).

Каркасы `skeleton_ready` (пустые `ACT_*`) сюжетом **не заполнять** в том же задании; для них достаточно проверки `# BRIEF:` и `metadata.md`.

## Слоты

В `script.md` только `NARRATOR_NATIVE_<язык>` и `NARRATOR_TARGET_<язык>`. Суффикс языка = `NATIVE_LANG` / `TARGET_LANG`.

Голос берётся из ключей конфига, не из имени слота: `NARRATOR_NATIVE_*` → `MENTOR_NATIVE`, `NARRATOR_TARGET_*` → `MENTOR_TARGET`. Слоты `MENTOR_*` в сценарий не писать.

В `ACT_1`–`ACT_9` большинство связок содержат только `NARRATOR_NATIVE_<язык>`. Целевой слот не ставится в каждую связку.

Там, где вкрапление есть, сразу после `NARRATOR_TARGET_<язык>` идёт `NARRATOR_NATIVE_<язык>_translate` с тем же ID и **тем же темпом, что `NARRATOR_NATIVE` в этом акте** (`ACT_1`–`ACT_3`: `0.85`, `ACT_4`–`ACT_6`: `0.82`, `ACT_7`–`ACT_9`: `0.80`). Голос тот же `MENTOR_NATIVE`. Пример: `[005|NARRATOR_NATIVE_en_translate|0.85]` в `ACT_2`.

В хуке `000` три разных слота, чтобы кэш не затирал строки: `NARRATOR_NATIVE_en`, `NARRATOR_NATIVE_en_scene`, `NARRATOR_NATIVE_en_lantern`. Слот `_slow` в сценарий не добавлять. Один смысловой ID на связку; внутри связки каждый слот один раз. ID только возрастают.

В `RECALL` допустим второй целевой слот `NARRATOR_TARGET_<язык>_repeat`. Это медленный повтор той же фразы, голос тот же `MENTOR_TARGET`. В `mode=target_only` слоты с суффиксом `_repeat` не озвучиваются.

## Смена кадра

В том месте блока, где картинка должна смениться, одна строка:

`[IMAGE|01] A narrow stone lane at night, rain on the roofs, a wooden door under a short eave, warm light in a high window`

Номер — файл `images/01.jpg`. Текст — что нарисовано, по-английски, без текста в кадре; обычно это спокойный вид от первого лица без лишней суеты, но в кадре допустимы исторические личности (если попадают в сюжет), персонажи (в фэнтези-сеттинге) и местные жители (если их действия показывают быт эпохи — в мягком свете, издалека, со спины или вполоборота, без резкой мимики). Строка не озвучивается. Пока нет следующей метки, на экране остаётся этот кадр.

**Распределение изображений по актам:** в первых трёх актах (`ACT_1`–`ACT_3`) должно быть **около 6 изображений** (~2 смены кадра на акт, примерно каждые 9 связок, чтобы начало прогулки было визуально насыщенным), а в `ACT_4`–`ACT_9` — по 1 изображению на акт (итого около **12 изображений** на выпуск). В каждом проходе (`ACT`, `RECALL`, `PLOT_TARGET`) метки `[IMAGE|01]`–`[IMAGE|12]` стоят в соответствующих сценам местах. Сборка в момент смены растворяет кадры через прозрачность 1.5 с. `generate_images.py` берёт описания из этих строк.

## Четыре фазы

Сюжет и порядок сцен берутся только из `# BRIEF:` эпизода. В `ACT_1`–`ACT_9` красота только в `NARRATOR_NATIVE`: связные предложения, свет, звук, запах, фактура места. Плотность каждого `NARRATOR_NATIVE` в `001`–`162` — **4–5 полных предложений, 55–70 слов** без сжатия к финальным актам; именно 9 актов (162 связки) дают актовой части длительность **~90–110 минут**. `NARRATOR_TARGET` — A1: настоящее время, короткая мысль в актах 1–3, 1–2 предложения в актах 4–9; без придаточных, прошедшего и сослагательного. **Испанский:** без роботического «Tú» в каждой строке — см. QA. **Словарь:** все ключевые слова из `Слова:` в `# BRIEF:` должны появиться в `NARRATOR_TARGET` в сюжетных актах. Внутри реплик нет других скобок, HTML и markdown.

Оценку минут одной русской строкой `#` в начале `script.md` (ориентир: акты ~90–110 мин, вся речь ~330–360 мин). Остаток до 600 минут — тихий фон на сборке, не строками сценария.

**Плавный уход в сон.** Темп голоса **снижается** от первых актов к поздним актам, `RECALL` и финалу плейлиста — не держи «бодрый» `0.88` в закреплении.

**Три части сценария, три прохода.** В `script.md` всегда есть все три части. Сдача без любой из них не готова.

1. Проход 1: `ACT_1`–`ACT_9` — основной сюжет на родном языке, ровно 162 связки (~90–110 мин). Редкие вставки `NARRATOR_TARGET` и сразу за ними `NARRATOR_NATIVE_*_translate` остаются только здесь.
2. Проход 2: `RECALL_1`–`RECALL_3` — сопоставление тех же 162 сцен (см. ниже).
3. Проход 3: `PLOT_TARGET_1`–`PLOT_TARGET_3` — тот же основной сюжет целиком на выбранном языке, плюс `PLAYLIST_SEQUENCE`.

Не сжимай вторую и третью части, чтобы вместить их в тот же ответ, что и сюжет. Проходы 2 и 3 не придумывают новый сюжет и не заполняются шаблоном.

Пропорция **1 к 1**. В `ACT_1`–`ACT_9` ровно **18 связок на акт**, всего **162**. В `RECALL_1`, `RECALL_2`, `RECALL_3` ровно **54 связки на блок**, всего **162**: по одной связке на каждую сцену `001`–`162`, ничего не выкидывая. `RECALL_1` = сцены `001`–`054` (`ACT_1`–`ACT_3`), `RECALL_2` = `055`–`108` (`ACT_4`–`ACT_6`), `RECALL_3` = `109`–`162` (`ACT_7`–`ACT_9`). ID закрепления не повторяют ID сюжета и идут следом: сцена `N` → recall `N+162`.

**Сборка RECALL сопоставлением.** Для каждой сцены акта открыть её `NARRATOR_NATIVE` и по ней собрать пару recall. Источник сюжета — только этот абзац. Порядок предметов и действий тот же.

Исключение: короткие `NARRATOR_TARGET` внутри актов и сразу идущий за ними `NARRATOR_NATIVE_*_translate` в recall не переносятся и сюжетом не считаются. Это вкрапление изучаемого языка, которое в акте уже повторено на родном. В recall нет слота `_translate` и нет пары «испанский → родной перевод».

Запрещено: общая рамка («Tú estás aquí», «El aire es suave», «La noche es tranquila», «Tú puedes descansar»), подстановка английской фразы в испанскую строку, копирование короткой вставки `TARGET` из акта вместо пересказа сцены.

Порядок одной связки recall:
1. Взять `NARRATOR_NATIVE` сцены `N`.
2. Английская строка recall — сжатие этого абзаца, те же образы, без новых деталей.
3. `NARRATOR_TARGET` — перевод 1:1 пункта 2, значит и сцены `N`.
4. `_repeat` — дословная копия пункта 3.

На QA для каждой пары `N` / `N+162` проверить, что испанский идёт по сюжету сцены акта. Рассинхрон — переписать связку recall, не акт.

**Сюжет на выбранном языке, `PLOT_TARGET_1`–`PLOT_TARGET_3`.** Это не фильтр плейлиста и не повтор коротких вставок из актов. В скрипте лежат отдельные строки. Сцена `N` → ID `N+324` (`001`→`325` … `162`→`486`). `PLOT_TARGET_1` = сцены `001`–`054`, `PLOT_TARGET_2` = `055`–`108`, `PLOT_TARGET_3` = `109`–`162`.

В связке только `NARRATOR_TARGET` (**`0.75`**) и `[PAUSE|2.5]`. Родного текста, `_translate` и `_repeat` здесь нет. Текст — пересказ `NARRATOR_NATIVE` сцены `N` на выбранном языке, 1:1: те же предметы и действия, тот же порядок, без новых деталей. Короткая вставка `TARGET` из акта сюда не копируется.

1. **Хук `000`** (внутри `ACT_1_<SCENE>`, до первого слова изучаемого языка). Три реплики только `NARRATOR_NATIVE`, темп `0.88`. Паузы не длиннее 1.5 с (`[PAUSE|1.5]`). Смысл: тело отпускает день; воздух и звук места из `# BRIEF:`. **Третья реплика** (`NARRATOR_NATIVE_en_lantern`): мягко обозначь **ритм выпуска** — история идёт на родном языке, изучаемый язык появляется редкими спокойными фразами, **без** урока, задания и «нужно запомнить»; слушателю достаточно оставаться в образе.
2. **Фаза 1, `ACT_1_<SCENE>`–`ACT_3_<SCENE>`.** По **18 связок** в каждом акте (ID `001`–`054`), ~85% родного и ~15% изучаемого, **около 6 изображений** (`[IMAGE|01]`–`[IMAGE|06]`, ~2 на акт). Связки без TARGET: `NARRATOR_NATIVE` **`0.85`** → `[PAUSE|1.5]` между строками. Целевой язык в **3–4 связках акта**. Связка **с** TARGET: `NARRATOR_NATIVE` (`0.85`) → `[PAUSE|1.5]` → `NARRATOR_TARGET` (`0.78`) → `[PAUSE|1.5]` → `_translate` (`0.85`) → **`[PAUSE|1.5]`** (конец связки). В `ACT_1`–`ACT_6` пауз длиннее `1.5` с нет.
3. **Фаза 2, `ACT_4_<SCENE>`–`ACT_6_<SCENE>`.** По **18 связок** (ID `055`–`108`), ~70% / ~30%, обычно по 1 изображению на акт (`[IMAGE|07]`–`[IMAGE|09]`). `NARRATOR_NATIVE` **`0.82`**. TARGET в **5–6 связках акта**; в такой связке `NARRATOR_TARGET` **`0.75`**, `_translate` **`0.82`**, **`[PAUSE|1.5]`** в конце связки (в `ACT_1`–`ACT_6` все паузы не длиннее `1.5` с).
4. **Фаза 2б, `ACT_7_<SCENE>`–`ACT_9_<SCENE>`.** По **18 связок** (ID `109`–`162`), ~70% / ~30%, по 1 изображению на акт (`[IMAGE|10]`–`[IMAGE|12]`). `NARRATOR_NATIVE` плавно замедляется до **`0.80`**. TARGET в **5–6 связках акта**; в такой связке `NARRATOR_TARGET` **`0.75`**, `_translate` **`0.80`**, **`[PAUSE|2.0]`** в конце связки (между внутренними строками `[PAUSE|1.5]`; в `ACT_7`–`ACT_9` без пауз длиннее `2.0` с). Суммарно `ACT_1`–`ACT_9` дают **~90–110 минут** актовой части.
5. **Фаза 3, `RECALL_1`, `RECALL_2`, `RECALL_3`.** Пошаговое закрепление каждой сцены `001`–`162` (по 54 связки на блок). Каждая связка — новый ID `163`–`324`, строго:
   1. `NARRATOR_NATIVE` (**`0.80`**) — 2–3 предложения, 25–35 слов, **только** эта сцена.
   2. `[PAUSE|2.0]`
   3. `NARRATOR_TARGET` (**`0.75`**) — 4–5 предложений A1, **25–40 слов** (короткий EN → короткий ES, без искусственного раздувания): **перевод 1:1** сцены акта-пары по правилу «Сборка RECALL сопоставлением». Без лишнего «Tú» (см. QA).
   4. `[PAUSE|2.0]`
   5. `NARRATOR_TARGET_*_repeat` (**`0.70`**) — точный повтор пункта 3.
   6. **`[PAUSE|4.0]`**
6. **Фаза 4 — не новый текст.** `PLAYLIST_SEQUENCE` проигрывает три части по порядку, `repeat=1`:
   1. `ACT_1`–`ACT_3` (`mode=full`) — первые три акта (начало прогулки).
   2. `ACT_4`–`ACT_6` (`mode=full`) — средняя часть сюжета.
   3. `ACT_7`–`ACT_9` (`mode=full`) — поздние акты и уход в глубокий покой.
   4. `RECALL_1`–`RECALL_3` (`mode=full`) — закрепление.
   5. `PLOT_TARGET_1`–`PLOT_TARGET_3` (`mode=full, speed_mult=0.82`) — тот же сюжет на выбранном языке.
   Финал не заменяется строкой `target_only` по recall: испанский сюжет уже написан в `PLOT_TARGET`. Слоты `_repeat` в `target_only` по-прежнему не озвучиваются, но финальный проход их не использует. На sleep-канале дополнительно можно `SPEECH_SPEED_BIAS: 0.95` в `channel_config.md` (~5% медленнее TTS).

## Пример разметки

`es` / `en` — пример ритма, не сюжет. `<SCENE>` замени по `# BRIEF:`. В файле по 18 связок на акт (всего 9 актов, 162 связки) и по 54 на блок `RECALL` / `PLOT_TARGET`. Темпы и паузы — как в «Четыре фазы».

    # EPISODE: EP02_name
    # TARGET_LANG: es
    # NATIVE_LANG: en
    # BRIEF: … Слова: lluvia, piedra, noche.
    # Оценка хронометража: акты ~95–110 мин, всего речь ~330–360 мин. Остаток до 600 мин — тихий фон.

    ## BLOCK: ACT_1_<SCENE>
    [000|NARRATOR_NATIVE_en|0.88] Let the day slip from your shoulders, and let your hands rest open. Nothing you did today needs you now. The night can be slow.
    [PAUSE|1.5]
    [000|NARRATOR_NATIVE_en_scene|0.88] The air of this place is close and mild. A small sound repeats, and the dark around you stays kind.
    [PAUSE|1.5]
    [000|NARRATOR_NATIVE_en_lantern|0.88] Most of the night will stay in English, and now and then a short Spanish phrase will pass through, easy and slow. You can let the words arrive without holding them.
    [PAUSE|1.5]
    [001|NARRATOR_NATIVE_en|0.85] The nearest surface is cool under your hand. A small sound repeats in the same place. The air does not hurry. You stay with that sound.
    [PAUSE|1.5]
    [IMAGE|01] Cool stone under a hand at night, one small repeating sound, dim air, no people
    [002|NARRATOR_NATIVE_en|0.85] The same place is still around you. The light is lower than before. A quiet texture meets your hand.
    [PAUSE|1.5]
    [007|NARRATOR_NATIVE_en|0.85] Rain gathers in the seam between two stones and runs toward the gutter in a thin line.
    [PAUSE|1.5]
    [007|NARRATOR_TARGET_es|0.78] La lluvia es suave.
    [PAUSE|1.5]
    [007|NARRATOR_NATIVE_en_translate|0.85] The rain is gentle.
    [PAUSE|1.5]

    ## BLOCK: ACT_2_<SCENE>
    ## BLOCK: ACT_3_<SCENE>

    ## BLOCK: ACT_4_<SCENE>
    [055|NARRATOR_NATIVE_en|0.82] The air here is cooler than the room you left. One hand stays on the stone. The lamp behind you holds its small circle.
    [PAUSE|1.5]
    [055|NARRATOR_TARGET_es|0.75] El aire es fresco. La piedra es fría.
    [PAUSE|1.5]
    [055|NARRATOR_NATIVE_en_translate|0.82] The air is cool. The stone is cold.
    [PAUSE|1.5]

    ## BLOCK: ACT_5_<SCENE>
    ## BLOCK: ACT_6_<SCENE>

    ## BLOCK: ACT_7_<SCENE>
    [109|NARRATOR_NATIVE_en|0.80] Soft air inside the quiet room barely stirs the linen near your shoulders. Only faint lamp glow touches the stone corner.
    [PAUSE|1.5]
    [109|NARRATOR_TARGET_es|0.75] La luz baja descansa en el muro.
    [PAUSE|1.5]
    [109|NARRATOR_NATIVE_en_translate|0.80] The low light rests on the wall.
    [PAUSE|2.0]

    ## BLOCK: ACT_8_<SCENE>
    ## BLOCK: ACT_9_<SCENE>

    ## BLOCK: RECALL_1
    [163|NARRATOR_NATIVE_en|0.80] Warm rain finds you on the dark stone street. Water keeps to the middle of the road. A small lamp burns in a doorway ahead.
    [PAUSE|2.0]
    [163|NARRATOR_TARGET_es|0.75] Estás bajo la lluvia cálida. La calle es oscura y de piedra. El agua corre por el centro. Hay una luz pequeña en una puerta.
    [PAUSE|2.0]
    [163|NARRATOR_TARGET_es_repeat|0.70] Estás bajo la lluvia cálida. La calle es oscura y de piedra. El agua corre por el centro. Hay una luz pequeña en una puerta.
    [PAUSE|4.0]

    ## BLOCK: RECALL_2
    ## BLOCK: RECALL_3

    ## BLOCK: PLOT_TARGET_1
    [325|NARRATOR_TARGET_es|0.75] Estás bajo la lluvia cálida en la calle oscura de piedra. El agua corre por el centro. Una luz pequeña arde en una puerta.
    [PAUSE|2.5]

    ## BLOCK: PLOT_TARGET_2
    ## BLOCK: PLOT_TARGET_3

    ## PLAYLIST_SEQUENCE
    PLAY: ACT_1_<SCENE>, ACT_2_<SCENE>, ACT_3_<SCENE> (mode=full, repeat=1)
    PLAY: ACT_4_<SCENE>, ACT_5_<SCENE>, ACT_6_<SCENE> (mode=full, repeat=1)
    PLAY: ACT_7_<SCENE>, ACT_8_<SCENE>, ACT_9_<SCENE> (mode=full, repeat=1)
    PLAY: RECALL_1, RECALL_2, RECALL_3 (mode=full, repeat=1)
    PLAY: PLOT_TARGET_1, PLOT_TARGET_2, PLOT_TARGET_3 (mode=full, speed_mult=0.82, repeat=1)

## visual_prompts.md

- Одна строка `PROMPT: ` на кадр: ночной пейзаж, интерьер или деталь окружения от первого лица, либо спокойная сцена с историческими личностями (если попадают в сюжет), персонажами (в фэнтези-сеттинге) или местными жителями за тихим бытом эпохи (мягкий свет, спокойная поза, со спины, вполоборота или на расстоянии, без резких эмоций). Надписей и имён на изображении нет.
- `BASE_STYLE_PROMPT` в строки не вставлять: `generate_images.py` добавит его сам.
- Каждая строка заканчивается на `16:9, no text`.

## motion_prompts.md

- Отдельный файл в папке эпизода для I2V-анимации кадров в ComfyUI (`images/01.jpg`–`images/12.jpg`), не смешивается с `visual_prompts.md`.
- На английском языке, строго по одной строке на каждый кадр из `visual_prompts.md` в формате `MOTION [01]: ...` (`01`–`12` совпадают с `images/XX.jpg` и `[IMAGE|XX]`; если в `review.json` заданы `comfy_frames` / `animate_frames`, их можно отметить пометкой `[PRIORITY]` в комментарии, но заполняются все кадры).
- Характер движения — сонный, плавный и пригодный для зацикливания: почти неподвижная камера (`locked camera` или едва заметный `slow subtle push/breathing drift` без панорам, резкого зума и смены ракурса), мягкая локальная физика сцены (падающий дождь, медленные круги на воде, ровное дыхание пламени масляной лампы, лёгкое покачивание мокрых листьев, тонкие струйки по камню), при этом стены, колонны, мебель и горизонт остаются неподвижными, новые люди не появляются.
- Объём: 1–2 ясных предложения (20–40 слов) на кадр; в конце файла — одна общая строка `NEGATIVE: ...` для ComfyUI (без рывков камеры, мерцания, искажения архитектуры и появления фигур).

## Остальные файлы

- `metadata.md` — `## English Metadata` и `## Russian Metadata` по `templates/episode_metadata.md`.
- `motion_prompts.md` — заполняется вместе с `visual_prompts.md` под I2V-анимацию в ComfyUI.
- `script_ru.md` не обязателен: озвучка на этом пути делает только `voiceover.mp3`.