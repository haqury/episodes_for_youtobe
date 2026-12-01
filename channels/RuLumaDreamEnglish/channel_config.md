# Конфиг канала: isekai sleep language

Шаблон-пакет «обучение языку во сне / isekai comprehensible input».

## Ниша

- Тема: изучение английского языка на слух (Comprehensible Input / TPRS), уютное ночное погружение перед сном.
- Уровень: A1. Одно новое слово за раз, 3–4 знакомых слова вокруг.
- Формат: длинные аудио-ролики (~95–110 мин акты, ~330–360 мин всей речи, остаток до 600 мин — тихий ambient).
- Подача: ночное путешествие от первого/второго лица. Разрешены: исторические личности (если органично попадают в сюжет), персонажи и спутники (если это фэнтези-сеттинг), а также местные жители (если их спокойные действия описывают быт тех времён). В кадре фигуры подаются спокойно и ненавязчиво (в мягком свете, со спины, вполоборота или на расстоянии).
- Запреты: никакого хоррора, никаких медицинских обещаний про сон («выучишь язык во сне», «лечит бессонницу»), никаких внезапных поворотов и вопросов к зрителю.

## Машинные ключи (читает `scripts/isekai_config.py`)

Строки ниже должны оставаться обычными строками `KEY: value`, вне блоков кода.

TARGET_LANG: en
NATIVE_LANG: ru
MENTOR_NATIVE: ru-RU-DmitryNeural
MENTOR_TARGET: en-US-BrianNeural
NPC_TARGET: en-US-BrianNeural
SPEECH_SPEED_BIAS: 0.96
SPEECH_PITCH: -12Hz
BASE_STYLE_PROMPT: cozy dark anime illustration, muted desaturated colors for sleep, night jungle or ancient stone or temple, warm rain, a small pool of dim lantern light on wet leaves or stone, chiaroscuro, no text, no neon, no horror
Channel Name: RuLumaDream: Английский во сне
Handle: @RuLumaDreamEnglish

## Целевая аудитория

- Кто смотрит: русскоязычные взрослые, которые учат английский с нуля и слушают перед сном или фоном.
- Возраст: 18–45.
- География: русскоязычная аудитория (родной язык зрителя — `NATIVE_LANG: ru`).
- Боль или желание: «хочу начать понимать английский на слух без учебника и зубрёжки».
- Что зритель должен сделать после ролика: подписаться, включить следующий эпизод.

## Тон голоса

- Спокойный, тёплый, медленный. Обращение на «ты» (второе лицо).
- Роли-слоты в `script.md`: `NARRATOR_NATIVE_ru`, `NARRATOR_NATIVE_ru_translate`, `NARRATOR_TARGET_en`, `NARRATOR_TARGET_en_repeat`. Один смысловой ID на микро-сцену. Голоса в конфиге: `MENTOR_NATIVE`, `MENTOR_TARGET`, `NPC_TARGET`.
- Запрещено: грамматические лекции, списки из 20 существительных, вопросы, «вдруг», «внезапно».

## Правила генерации

- Правило генерации: `.cursor/rules/isekai_sleep_writer.md`.
- Сценарий только в скобочной разметке смысловых ID: `ACT_1`–`ACT_9` (162 связки + хук `000`), `RECALL_1`–`RECALL_3` (162 связки), `PLOT_TARGET_1`–`PLOT_TARGET_3` (162 связки), затем `## PLAYLIST_SEQUENCE` из 5 строк.
- Каждая вставка `NARRATOR_TARGET_en` в актах сразу получает точный перевод `NARRATOR_NATIVE_ru_translate`.
- `visual_prompts.md`: строки `PROMPT:` — только сцена на английском, `16:9, no text`.
- Дедуп: перед новым эпизодом сверять `backlog.csv` и `published.csv`.
- `Expected_Views`: медиана `Views_7d` из `published.csv`. Если публикаций нет — `1000-5000` и пометка `Тест`.

## Бэклог

Допустимые значения:

- `Status`: `idea` | `research` | `scripted` | `ready` | `published` | `dropped`
- `Priority`: `P0` | `P1` | `P2`

## Идентификаторы

- Slug папки (`channels/<slug>/`): `RuLumaDreamEnglish`
- Название канала: RuLumaDream: Английский во сне
- URL канала: https://www.youtube.com/@RuLumaDreamEnglish
- Дата запуска:
- Channel Name: RuLumaDream: Английский во сне
- Handle: @RuLumaDreamEnglish
