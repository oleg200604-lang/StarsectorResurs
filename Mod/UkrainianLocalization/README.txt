УКРАЇНІЗАТОР STARSECTOR - v0.4 (шрифти + інтерфейс + геймплей)

ВСТАНОВЛЕННЯ
1. Скопіюй папку UkrainianLocalization у <Starsector>/mods/
2. Запусти лаунчер -> Mods -> постав галочку "Українізатор".
Вимкнути: зніми галочку (файли гри не змінюються).

ЩО ВХОДИТЬ
- graphics/fonts/ : нові .fnt + .png з тими самими іменами, що й оригінал
  (orbitron* -> Exo 2, решта -> Play). Метрики (lineHeight/base) взято з оригіналу,
  тож інтерфейс не повинен "їхати".
- tools/generate_fonts.py : перегенерація шрифтів з оригінальних .fnt гри
  (python generate_fonts.py <Starsector>/starsector-core/graphics/fonts)
- tools/preview.py : швидкий перегляд результату
- fonts_src/ : TTF-шрифти та ліцензії OFL

ВАЖЛИВО
- Версію гри в mod_info.json ("gameVersion") за потреби зміни на свою;
  невідповідність дає лише попередження.
- Якщо в грі кирилиця все ще не з'являється (шрифти не підхопились з мода),
  напиши мені - розберемо.

ПЕРЕКЛАД (v0.2)
- data/strings/tooltips.json, tips.json, strings.json - готові файли для гри
  (strings.json: перекладено усі групи, включно з fleetInteractionDialog).
- translations/*.json - таблиці перекладу {"шлях": "текст"}; саме їх правити.
- tools/build_json.py <data/strings з гри> - перезбирає data/strings/* з оригіналу + таблиць;
  перевіряє токени ($var, %s, %d), переноси рядків і наявність кожного символу в усіх шрифтах.

ТЕРМІНОЛОГІЯ: flux = флюкс (жорсткий/м'який), combat readiness = бойова готовність (CR),
supplies = припаси, fuel = пальне, crew = екіпаж, marines = морпіхи, hullmod = модифікація корпусу,
story points = сюжетні очки, ordnance points = очки озброєння, deployment points = очки розгортання.
У шрифтах немає « » - використовуй „ “ та ’ (апостроф).

v0.3 - ДОДАНО (data/ - готові файли; translations/ - таблиці для редагування)
- CSV (tools/build_csv.py <data гри>; translations/*.tsv, рядок: id<TAB>колонка<TAB>текст, \n = перенос):
  skill_data (назви навичок), personalities, abilities, submarkets, commodities, industries,
  market_conditions, special_items (назви), hull_mods (назви + короткі описи).
- JSON (tools/build_json.py): default_ranks (звання/посади), default_fleet_type_names.
- Ще НЕ перекладено: описи хулмодів (desc/sModDesc, з %s), цитати навичок, описи індустрій/умов/предметів,
  fleetInteractionDialog, назви й описи кораблів/зброї/систем, діалоги й квести.

v0.4 - ДОДАНО (геймплей; діалоги/лор свідомо пропущено)
- ship_data: назви кораблів (транслітерація) і класи (designation) - 307 клітинок.
- weapon_data: назви зброї (описові - переклад, іменні - транслітерація), роль (primaryRoleStr), тултіпи customPrimary/customAncillary.
- wing_data: ролі винищувачів; ship_systems: назви систем.
- hull_mods: повні описи (desc) і описи S-мод (sModDesc) замість лише назв/коротких описів.
- Нова термінологія: ПО = ближня оборона (point defense); РМД/РСД/РВД = ракета малої/середньої/великої дальності (SRM/MRM/LRM); ЕМІ = EMP.
- НЕ перекладається модом (текст формується кодом гри): тултіпи хулмодів з "<created in script>" (Ballistic Rangefinder, Missile Autoloader, High Scatter Amplifier, Hi-Res Sensors, Converted Hangar...),
  а також слова, що підставляються замість %s (напр. "halved", "fire"/"transfer command" у деяких описах) - вони лишаться англійською.
- Збірка: python build_csv.py <data гри>  (усі таблиці), або з іменами: build_csv.py <data> ship_data weapon_data

v0.4.1 - skill_data: цитати та підписи авторів навичок (53 шт.).
Жовті рядки ефектів навичок ("+50% maneuverability", "Affects:", "Elite") генерує Java-код гри - потрібні вихідники starfarer.api.zip.

v0.5.0
- strings.json: fleetInteractionDialog (160 рядків: результати бою, відступ, абордаж, підказки до кнопок).
  build_json.py тепер дозволяє ПРОПУСКАТИ в перекладі змінні $yourForcesWereOrYourSideWas, $fleetOrShip, $playerFleetOrShip
  (в них англійські слова "Your forces were", "fleet"/"ship", які не можна перекласти).
- descriptions.csv (translations/descriptions.tsv, ключ "ТИП:id" через те, що id повторюються між типами):
  ACTION_TOOLTIP (33), RESOURCE (31), SHIP_SYSTEM (56) - повністю; для SHIP і WEAPON - лише короткі поля text2/text3
  (атрибуції, "Невпізнаний корабель", короткі описи Venture/Eagle/Falcon).
- ЩЕ НЕ ПЕРЕКЛАДЕНО в descriptions.csv: основний текст (text1) 178 кораблів і 129 одиниць зброї (~180 тис. знаків, здебільшого лор).

v0.6.0
- Підказки: desc для industries (33), market_conditions (100), special_items (39). $Market/$market - та сама змінна (різниця лише в регістрі першої літери), валідатор тепер це враховує.
- Місії (14 з mission_list.csv; тестові m2/m3 пропущено): назва (descriptor.json), брифінг (mission_text.txt), цілі й підписи сторін (MissionDefinition.java).
  Збірка: python tools/build_missions.py <data гри>; таблиця translations/missions.json ({"M": {id: {title, p[]}}, "J": {англ. фраза: переклад}}).
  У Java змінюються лише рядки в setFleetTagline/addBriefingItem; кирилиця записана як \uXXXX (файл лишається ASCII). Скрипт перевіряє, що решта коду ідентична оригіналу.
  Імена кораблів (TTS Invincible, ISS Black Star...) - ідентифікатори в коді, лишаються латиницею; у тексті - так само.
  НЕ ПЕРЕВІРЕНО В ГРІ: чи гра бере MissionDefinition.java з мода замість власного (якщо ні - ці рядки лишаться англійськими, брифінги й назви працюватимуть).
- Власні назви: Гегемонія, Домен, Колапс, Три-Тачіон, Діктат, Персейська Ліга, Шлях Луддитів, Лицарі Лудда, Залишки; люди й місця - транслітерація.

v0.7.0
- descriptions.csv: PLANET (38 типів планет, зір, чорна діра, туманності) і FACTION (11 фракцій).
- config/planets.json: назви 45 типів планет/зір. world/factions/*.faction (21 файл): displayName, displayNameWithArticle, displayNameLong, displayNameLongWithArticle.
  Збірка: python tools/build_names.py <data гри>; таблиця translations/names.json. Файли правляться точково, решта - побайтово як в оригіналі (скрипт перевіряє).
  Не змінювались: player.faction ("Your" - частина англійської фрази), *Prefix, *IsOrAre, *AOrAn (англійські граматичні допоміжні поля).
  ВІДОМЕ ОБМЕЖЕННЯ: гра складає речення навколо назв фракцій англійською, а назва вставляється в називному відмінку ("... Гегемонія ...").
  Українські відмінки неможливі без правки Java; це поза межами data/.

v0.8.0 (проміжна)
- descriptions.csv, тип CUSTOM: перекладено 138 з 185 записів (орбітальні об'єкти, світи й станції Сіндрії, Корвуса, Валгалли, Еос Ексодус, Гібрасила, Ацтлана, Дузаха, Заган, Туле, покинуті кораблі, мегаструктури, комунікаційні буї).
  ЩЕ НЕ перекладено: станції/світи в кінці списку (Магек-Максіос-сектор частково, Фікенхільд-Суддене-Аілмар та ін. Тулійський кластер, Галатія, святині Луддитів, sd7s_* досьє персонажів Діктату).
  Збірка: python tools/build_csv.py <data гри> descriptions

v0.9.0
- CUSTOM завершено (185/185, зокрема досьє sd7s_*, святині, станції). TERRAIN (16) і ASTEROID (1) завершено.
- SHIP: перекладено 24 з 178 (дрони/Загроза-заглушки, Онслот, Астрал, Атлас, Конквест, Парагон, Одіссей, Домінатор, Аврора, Апогей, Венчур, Іґл, Фалкон, Медуза, Шрайк) + text2 там, де був англійською.
  ЩЕ НЕ перекладено: SHIP (154), WEAPON (129, ~11 тис. слів), GALLERY (95, ~4,6 тис. слів).

ЗБІРКА І ПЕРЕВІРКА ДІАЛОГІВ
- python tools/dialogues.py extract <data гри> — створює translations/dialogues_pending.json для перегляду неперекладених діалогів.
- python tools/dialogues.py coverage — показує кількість перекладених клітинок діалогів.
- python tools/dialogues.py build <data гри> — збирає data/campaign/rules.csv та data/campaign/rules/askoniaCrisis2.csv.
Перекладено першим пакетом: загальні привітання, ринкові повідомлення та зв'язок із портовою адміністрацією.
Перекладено другим пакетом: загальні описи барів і фракційні бари.
Перекладено третім пакетом: фракційні вітання для зв'язку, зокрема піратів і незалежних шахтарів.
Перекладено четвертим пакетом: комунікації Залишків, покинутих кораблів і флотів Майраату.
Також перекладено стандартні повідомлення доставки й поповнення запасів, ринкові дії та наслідки дефіциту продовольства.
Перекладено вступну кампанійну лінію Галатії: переговори, місії з даними й ядром ШІ, стабілізацію точок стрибка та звіт у Корвусі.

ЗБІРКА І ПЕРЕВІРКА
- python tools/build_all.py <data гри> — збирає CSV, JSON, місії та назви за один запуск.
- python tools/check_coverage.py <data гри> — показує поточну кількість перекладених записів.
