# Изменения

## [0.14.0](https://github.com/Muratovnik/tolmach/compare/v0.13.1...v0.14.0) (2026-12-15)

### Highlights

Каталоги сверены с Valheim 1.0.32 и 28 обновлёнными модами. В Fertilizer переведены подсказки для ягод и роста лозы. GroupHUD использует свой русский перевод карточек и команд. ([61f4e74](https://github.com/Muratovnik/tolmach/commit/61f4e747a35e64d310bae726cd4895fce0844134))

### Features

- В консоли при запуске теперь одна сводка вместо отдельных предупреждений по каждому моду. Подробности остаются в `BepInEx/config/Tolmach.runtime.txt`. Если файл недоступен, Tolmach пишет их в журнал. ([f72018f](https://github.com/Muratovnik/tolmach/commit/f72018f6313fa2aeedf8b171435af41303987a21))
- **Fertilizer:** добавлены строки «Рост» и «Ягоды» с названием костной муки. Обновлены ключи подкормки и сообщения «Уже подкормлено». ([50ea536](https://github.com/Muratovnik/tolmach/commit/50ea536dbf4d83756aac8567dd6da04cbad80f5c))
- **Интерфейс:** переведены единицы времени и расстояния в GroupHUD, описание сочетаний клавиш в Configuration Manager и ожидание свёрнутой игры хоста без таймера в Network Performance System. ([50ea536](https://github.com/Muratovnik/tolmach/commit/50ea536dbf4d83756aac8567dd6da04cbad80f5c))

### Bug Fixes

- В Adventure Backpacks и Shield Me Bruh переведён индикатор загрузки политики конфиденциальности. Исправлены два предупреждения при запуске. ([bf9f3f7](https://github.com/Muratovnik/tolmach/commit/bf9f3f760a4a50bd4fcabf97ba09b9b27943563d))
- При повторной загрузке словаря Tolmach восстанавливает недостающие описание навыка Fermenting и подписи кнопок Q, S и R в Quick Stack. Уже заданные переводы сохраняются. ([4eaa7c0](https://github.com/Muratovnik/tolmach/commit/4eaa7c0ecc0a4b3746eb2958d52e01ba610df989))
- Обновлены привязки сообщений Adventure Backpacks, World Edit Commands и Infinity Hammer, кнопки сброса настроек и версий в предупреждениях Warfare и More World Locations. Убраны правила для отсутствующего в новой версии святилища испытаний. ([61f4e74](https://github.com/Muratovnik/tolmach/commit/61f4e747a35e64d310bae726cd4895fce0844134))

## [0.13.1](https://github.com/Muratovnik/tolmach/compare/v0.13.0...v0.13.1) (2026-12-13)

### Highlights

Tolmach быстрее загружается в профилях с большим количеством модов. При поиске строк для перевода он пропускает подробный разбор методов, которые не выводят текст на экран. ([af3e9d4](https://github.com/Muratovnik/tolmach/commit/af3e9d46d2e27c290e8564682f21735bca3e818b))

### Bug Fixes

- При первом запуске Valheim, пока игрок ещё не выбрал язык, Tolmach мог пропускать переводы модов с `LocalizeKey` и записывать в журнал предупреждение `NullReferenceException`. Теперь он добавляет переводы, когда игра подготовит словарь. ([e5eed5e](https://github.com/Muratovnik/tolmach/commit/e5eed5e6387b6e11292fcc905e8aa5238fde2ade))

## [0.13.0](https://github.com/Muratovnik/tolmach/compare/v0.12.0...v0.13.0) (2026-10-20)

### Highlights

Исправлены строки, которые оставались английскими. Предметы Air Animals снова называются «Нектар» и «Белок жука», когда LocalizationCache не даёт моду загрузить свой перевод. Длительность в подсказке еды пишется как «25 мин 30 с», в GroupHUD — минуты и метры по-русски. У подношений More World Locations, которые раньше показывали общее описание ключа склепа, теперь своё описание.

### Features

- **Единицы времени и расстояния:** в подсказке еды длительность пишется как «25 мин 30 с»; в GroupHUD переведены минуты, секунды и метры, а также ответы команд `/party demo` и `/p`. ([cd82f13](https://github.com/Muratovnik/tolmach/commit/cd82f13e6035bc647460f45a70d8282e742cc611))
- **Описания предметов:** правило перевода в подсказке игры можно ограничить названными предметами. Так у ключа потайной двери и подношения жертвенного алтаря More World Locations появилось своё описание вместо общего описания ключа склепа. ([2b489bf](https://github.com/Muratovnik/tolmach/commit/2b489bff58f07ebf65a0be6ec4eecaad77b2e28c))

### Bug Fixes

- **Собственный перевод модов с LocalizeKey:** если загрузчик мода не доходит до словаря игры, например потому что LocalizationCache пропускает его после кеширования, Tolmach показывает собственный русский перевод мода. Так оставались английскими названия и описания предметов Air Animals. ([b63be98](https://github.com/Muratovnik/tolmach/commit/b63be98e03ee5137317cf6555f73f544835d3459))

## [0.12.0](https://github.com/Muratovnik/tolmach/compare/v0.11.0...v0.12.0) (2026-10-20)

### Highlights

Исправлены строки, которые оставались английскими. Кнопка «Take All» в контейнерах снова переведена, хранилища в подсказках My Little UI называются «Смола (груда)» вместо «Смола Pile», моды Jötunn показывают свой русский перевод вместо немецкого или английского. В подсказке еды исцеление пишется как «5 ОЗ/тик», таймер саженцев Plant Everything — «Созреет через 50 мин 00 с». Каталоги сверены с новыми версиями восьми модов, добавлены Dive In и GroupHUD: перевод охватывает **109 модов**.

### Features

- **Обновлённые моды:** каталоги сверены с Adventure Backpacks 2.4.5, Plant Everything 1.21.4, Portal Preview 1.5.1, Upgrade World 1.86.0, Valheim Visual Enhanced 0.5.24, Wacky's Database 2.5.40, Valheim Community Patch 0.37.0 и Network Performance System 1.18.0. ([e63c74a](https://github.com/Muratovnik/tolmach/commit/e63c74a77277d4b6566864c5d382364d5c811a3f))
- **Новые моды:** добавлены Dive In и GroupHUD; переведены таймеры роста саженцев Plant Everything. ([eb1e371](https://github.com/Muratovnik/tolmach/commit/eb1e371665fcb2532b673a4b5b71a9d23b4d630b))
- **Подсказки и подписи:** переведены названия клавиш и подсказки пополнения Azu Crafty Boxes, оставшиеся подписи Comfort Tweaks и Better Archery, вкладки молота Crafty Carts Remake («Повозки») и Seed Bed («Коллекция»). ([40ddc70](https://github.com/Muratovnik/tolmach/commit/40ddc70bf4e51f9153d9f3a187f5766d50d15983)) ([1d80532](https://github.com/Muratovnik/tolmach/commit/1d8053205ba198060c742c589cc986355f5b51a0))
- **Warfare, Armory, More World Locations:** переведены названия эффектов оружия Warfare, ящики Armory («Груз», «Хранилище»), ключи, переключатель и алтарь подземелий More World Locations. ([fee65f8](https://github.com/Muratovnik/tolmach/commit/fee65f8897ed72d23c0d8f6fa3a995b0b7331abb)) ([1d80532](https://github.com/Muratovnik/tolmach/commit/1d8053205ba198060c742c589cc986355f5b51a0))
- **Valheim:** переведены подсказка повозки и единица исцеления в подсказке еды («ОЗ/тик»). ([14e1bda](https://github.com/Muratovnik/tolmach/commit/14e1bdaed3ff65f38985fab6a3ceaa2c4f2c12fd))

### Bug Fixes

- **Общий словарь LocalizationCache:** мод, который при выборе языка пишет английский текст в свой экземпляр локализации, больше не меняет основной словарь игрока. Так оставалась английской кнопка «Take All» Quick Stack Store. ([b7e8caf](https://github.com/Muratovnik/tolmach/commit/b7e8caf34b215a44fb54faca66744e39fd8366e9))
- **Названия хранилищ:** название контейнера переводится и в подсказке, которую другой мод заново собирает из поля имени. ([593ed78](https://github.com/Muratovnik/tolmach/commit/593ed785acb2c93b2393b92a9e01a09a84de952d))
- **Моды Jötunn:** если Jötunn опубликовал строку мода на первом зарегистрированном языке, например немецком, или мод зарегистрировал русский перевод позже, Tolmach показывает собственный русский перевод мода. ([95c546e](https://github.com/Muratovnik/tolmach/commit/95c546ef942b87d41a45776c762d7620c273eab0))
- **Подсказка еды:** строка исцеления переводится при любом цвете, который задаёт подсказка. ([5e7bd10](https://github.com/Muratovnik/tolmach/commit/5e7bd10eb365db5f406d7b3950be4d368b8c27c2))
- **Portal Preview 1.5.1:** перевод ответов консольной команды снова работает после изменения имени обработчика в новой версии мода. ([7969a73](https://github.com/Muratovnik/tolmach/commit/7969a73cdf66b41ac4e519039bd6d74015d0804e))
- **Диагностика:** предупреждение об ошибке регистрации ключа в моде называет исходное исключение. ([ea2099a](https://github.com/Muratovnik/tolmach/commit/ea2099a6a3a9a3b757dca0ec94562f9ca21eb3b8))

## [0.11.0](https://github.com/Muratovnik/tolmach/compare/v0.10.0...v0.11.0) (2026-10-18)

### Highlights

Переведены названия, которые моды собирают из английских частей. Хранилища Dynamic Storage Materials теперь называются «Кремень (груда)» вместо «Кремень Pile». В подсказке удобренного растения Fertilizer сорт удобрения показан по-русски. Святилище испытания More World Locations просит подношение по-русски: «Нужно 10 шт.: смола.». Подписи, которые игрок задал сам, и сундуки других модов не меняются.

### Features

- **Составные названия:** перевод названий, которые мод собирает из своих частей, действует только в тех методах мода или игры, где мод их собирает. Название хранилища переводится только у контейнеров с компонентом хранилища этого мода. ([94f43ee](https://github.com/Muratovnik/tolmach/commit/94f43ee839e8aed8f7f4e246fb979a8a65c20c91))
- **Dynamic Storage Materials, Fertilizer, More World Locations:** переведены стиль хранилища («груда», «бочка», «ящик») и смешанные группы материалов в подсказке, сводке редактора, быстрой постройке и предпросмотре подписи; сорт удобрения в подсказке растения; названия подношений в сообщениях святилища. ([6e5d04e](https://github.com/Muratovnik/tolmach/commit/6e5d04e7f55ddc1fbb18f139b7ad1469e76fb976))

### Bug Fixes

- **More World Locations:** сообщения святилища испытания о том, что святилище занято, испытание не началось или недоступно, а также о нехватке места для появления противников оставались английскими. Теперь они переведены. ([6e5d04e](https://github.com/Muratovnik/tolmach/commit/6e5d04e7f55ddc1fbb18f139b7ad1469e76fb976))

## [0.10.0](https://github.com/Muratovnik/tolmach/compare/v0.9.1...v0.10.0) (2026-10-18)

### Highlights

Исправлена массовая пропажа переводов: с модом LocalizationCache английский текст других модов затирал русский, и вместо «Верстака» появлялся «Workbench». Перевод охватывает **107 модов** и Valheim 1.0.20: добавлены Fertilizer, Forest Gammeltroll, Why Sleep Alone и Shield Me Bruh, Warfare 1.9.5 переведён целиком. Переведены и новые экраны обновлённых модов: редактор Dynamic Storage Materials 2.0, панель маршрута Portal Lines и святилище More World Locations.

### Features

- **Новые моды:** добавлены Fertilizer, Forest Gammeltroll, Why Sleep Alone и Shield Me Bruh; переведены сообщения Network Performance System об ожидании свёрнутой игры хоста. ([24bea1c](https://github.com/Muratovnik/tolmach/commit/24bea1c6c15e13d0c40b81b31fca2d0003e1466c))
- **Warfare:** с версии 1.9.5 мод не содержит своего русского перевода, поэтому переведены все 394 строки: оружие, щиты, боеприпасы, самоцветы, руны, медовухи и эффекты. Названия материалов и комплектов согласованы с Armory. ([d6dd446](https://github.com/Muratovnik/tolmach/commit/d6dd446ffc6d7471e7d0ec849371db99935afc25))
- **Обновлённые моды:** переведены панель маршрута и подсказка портала Portal Lines, святилище испытания Равнин More World Locations, подсказки геймпада и подзаголовки заставки Adventure Backpacks, ошибки подключения Humanoid Randomizer и Warfare. ([6bd31fd](https://github.com/Muratovnik/tolmach/commit/6bd31fd34603d9e088945101a6b8d04639040794))
- **Dynamic Storage Materials 2.0:** переведены новое хранилище материалов, подсказки, предупреждения, сообщения и редактор внешнего вида. Варианты выпадающих списков и слово стиля в названии хранилища остаются английскими. ([41e9537](https://github.com/Muratovnik/tolmach/commit/41e9537bd3220737a8116256fd277422993f229b))

### Bug Fixes

- **Пропавшие переводы:** запись английского текста через общий словарь LocalizationCache больше не заменяет уже показанный русский текст игры и модов. ([a13c880](https://github.com/Muratovnik/tolmach/commit/a13c880a6ef1c64807f7637ec67df98458c33593))
- **Совместимость:** каталоги сверены с Valheim 1.0.20 и 20 обновлёнными модами; правила перевода Infinity Hammer 1.90, Armory 1.4.3 и Dynamic Storage Materials 2.0.4 обновлены под их новый код. ([d6dd446](https://github.com/Muratovnik/tolmach/commit/d6dd446ffc6d7471e7d0ec849371db99935afc25))

## [0.9.1](https://github.com/Muratovnik/tolmach/compare/v0.9.0...v0.9.1) (2026-10-10)

### Highlights

Уточнены русские названия и описания в 23 каталогах, включая Adventure Backpacks, Odin's Steelworks, Norsemen и More World Locations. Исправлены обработка переводов на Mono и переносы строк Windows. Покрытие остаётся прежним: 103 мода и звуковые субтитры Valheim.

### Bug Fixes

- **Переводы:** исправлены смысл, терминология и формулировки названий, эффектов, материалов и перевозок; уточнено описание защиты от холода в Adventure Backpacks. ([781bf1a](https://github.com/Muratovnik/tolmach/commit/781bf1a71a37a4e23c874fce3197586bc36c1b27)) ([d3496c2](https://github.com/Muratovnik/tolmach/commit/d3496c2a6e936ca163bf00f0090346957f9d760d)) ([2c2c87e](https://github.com/Muratovnik/tolmach/commit/2c2c87e133dfefb6972dd6d825879da36054ea1f))
- **Языки:** русские значения Jötunn регистрируются только при выбранном русском языке, чтобы не попадать в таблицу другого языка. ([781bf1a](https://github.com/Muratovnik/tolmach/commit/781bf1a71a37a4e23c874fce3197586bc36c1b27))
- **Совместимость:** исправлены определение адресных переводов через Harmony-обёртки на Mono и проверка методов, ссылающихся на отсутствующие необязательные сборки. ([781bf1a](https://github.com/Muratovnik/tolmach/commit/781bf1a71a37a4e23c874fce3197586bc36c1b27))
- **Текст:** исправлены построчный перевод с переносами CRLF и обработка незакрытой угловой скобки рядом с тегами оформления. ([781bf1a](https://github.com/Muratovnik/tolmach/commit/781bf1a71a37a4e23c874fce3197586bc36c1b27))

## [0.9.0](https://github.com/Muratovnik/tolmach/compare/v0.8.0...v0.9.0) (2026-10-07)

### Highlights

Перевод охватывает **103 мода**. Добавлены шесть новых модов, обновлена поддержка текущих версий и исправлены английские названия пустых хранилищ и штатные имена неприручённых NPC.

### Features

- **Новые моды:** добавлены Circlet Extended, Odins Food Barrels, Portal Preview, Upgrade World, Achievement Enabler и Valheim Community Patch; расширен перевод редактора Butchers Hall. ([21c4fa2](https://github.com/Muratovnik/tolmach/commit/21c4fa2d5ea8f03d33ed89b5d9e53889cb65bf01))
- **Совместимость:** каталоги сверены с текущим профилем, обновлена поддержка 17 версий модов и Valheim 1.0.17. ([21c4fa2](https://github.com/Muratovnik/tolmach/commit/21c4fa2d5ea8f03d33ed89b5d9e53889cb65bf01))
- **Руководства:** README, карточка пакета и руководства переписаны: установка и первый запуск, фактическое покрытие, источники и границы проверки описаны отдельно для игроков и разработчиков. ([21c4fa2](https://github.com/Muratovnik/tolmach/commit/21c4fa2d5ea8f03d33ed89b5d9e53889cb65bf01))

### Bug Fixes

- **Хранилища:** исправлены английские названия пустых хранилищ Dynamic Storage; сохранённые значения не меняются. ([21c4fa2](https://github.com/Muratovnik/tolmach/commit/21c4fa2d5ea8f03d33ed89b5d9e53889cb65bf01))
- **NPC:** переведены штатные имена неприручённых NPC Norsemen, включая Ulf. Пользовательские имена приручённых NPC сохраняются. ([21c4fa2](https://github.com/Muratovnik/tolmach/commit/21c4fa2d5ea8f03d33ed89b5d9e53889cb65bf01))

## [0.8.0](https://github.com/Muratovnik/tolmach/compare/v0.7.0...v0.8.0) (2026-10-02)

### Highlights

Пакет расширен до **97 модов**: добавлены четыре хранилища Muji, AAA Crafting, Recipe Sync и Smart Wishbone Updated. Переведены все 205 текущих счетчиков расширенной статистики MyLittleUI. Исправлены 47 строк каталогов и все 16 названий идолов Valheim: «Дерево Сражение Идол» теперь отображается как «Боевой идол из дерева».

### Features

- **Новые моды:** добавлены переводы Dynamic Storage Ammunition Piles, Butchers Hall, Forge и Materials, AAA Crafting, Recipe Sync и Smart Wishbone Updated. Список поддерживаемых пакетов и их версий согласован с каталогами. ([448144a](https://github.com/Muratovnik/tolmach/commit/448144a5d216720945cb86eac4f9447c6973bb89))
- **Статистика:** переведены подписи всех 205 текущих счетчиков MyLittleUI для Valheim 1.0.16; настройка их показа не меняется. ([448144a](https://github.com/Muratovnik/tolmach/commit/448144a5d216720945cb86eac4f9447c6973bb89))
- **Совместимость:** каталоги сверены с Configuration Manager 1.1.23 и Azu Crafty Boxes 1.8.27. Для Crafty Boxes дополнены сообщения количества предметов и ошибок подключения. ([448144a](https://github.com/Muratovnik/tolmach/commit/448144a5d216720945cb86eac4f9447c6973bb89))

### Bug Fixes

- **Идолы:** исправлены все 16 составных названий боевых и защитных идолов. Название переводится целиком при показе, сохраняя исходные ключи игры и имена предметов в сохранениях. ([448144a](https://github.com/Muratovnik/tolmach/commit/448144a5d216720945cb86eac4f9447c6973bb89))
- **Русские конструкции:** исправлены порядок слов и падежи в 47 строках каталогов, названия грузовых контейнеров, подписи ячеек хранилищ и вероятностей числа звезд CLLC. ([448144a](https://github.com/Muratovnik/tolmach/commit/448144a5d216720945cb86eac4f9447c6973bb89))
- **Crafty Boxes:** стандартный вопрос о получении предметов из сундуков переводится с разметкой и переносами LF/CRLF. Сообщения об ошибках переводятся при показе; исходные причины подключения и журналы сохраняются. ([448144a](https://github.com/Muratovnik/tolmach/commit/448144a5d216720945cb86eac4f9447c6973bb89))

## [0.7.0](https://github.com/Muratovnik/tolmach/compare/v0.6.2...v0.7.0) (2026-10-02)

### Highlights

Добавлен перевод интерфейса Configuration Manager, причин отказа подключения Conditional Config Sync и уведомления Async Save. Новые строки Social System, More World Locations и Wacky's Database переведены по текущим версиям. Пакет содержит переводы и дополнения для 90 модов.

### Features

- **Настройки:** переведены поиск, редактор значений и файлов, кнопки, подсказки синхронизации и кнопка главного меню Configuration Manager 1.1.22; сохранённые значения конфигурации не меняются. ([53a71b2](https://github.com/Muratovnik/tolmach/commit/53a71b25015b97e8eab3a956b267e9dfe621675a))
- **Подключение:** переведены причины отказа Conditional Config Sync 1.0.9 и рекомендации по восстановлению подключения; несколько причин обрабатываются построчно с сохранением имён модов и версий. ([53a71b2](https://github.com/Muratovnik/tolmach/commit/53a71b25015b97e8eab3a956b267e9dfe621675a))
- **Сообщения:** добавлены уведомление Async Save 0.6.0, сообщения синхронизации ресурсов и ошибки подключения Wacky's Database 2.5.38, заголовки раскрытия данных Adventure Backpacks 2.2.5. ([53a71b2](https://github.com/Muratovnik/tolmach/commit/53a71b25015b97e8eab3a956b267e9dfe621675a))
- **Совместимость:** каталоги обновлены для Social System 1.0.2, More World Locations AIO 5.1.7, Wacky's Database 2.5.38, Network Performance System 1.13.0 и Adventure Backpacks 2.2.5. Список поддерживаемых пакетов и версий согласован с каталогами. ([53a71b2](https://github.com/Muratovnik/tolmach/commit/53a71b25015b97e8eab3a956b267e9dfe621675a))

### Bug Fixes

- **Подключение:** имена модов в сообщениях Conditional Config Sync сохраняются целиком, даже если содержат двоеточия или начало известной фразы ошибки. Данные предыдущего отказа не используются после замены отчёта или сброса сессии. Причины без однозначной структуры остаются исходными. ([2e8d8ae](https://github.com/Muratovnik/tolmach/commit/2e8d8ae2c013605a7314ebbebca85bc068a9b9c4)) ([2461c46](https://github.com/Muratovnik/tolmach/commit/2461c4605722ce5ea05334223f1c3c0e2d6b4adf))

## [0.6.2](https://github.com/Muratovnik/tolmach/compare/v0.6.1...v0.6.2) (2026-10-01)

### Highlights

Уменьшена задержка при первом выборе рецепта брони с бонусом комплекта. В описаниях Recipe Description Expansion части комплектов показывают игровые русские названия и при переносах строк Windows. Обновлены каталоги для пяти новых версий модов.

### Bug Fixes

- **Крафт:** уменьшена стоимость первого поиска названий предметов и комплектов; после регистрации новых предметов описания обновляются. ([e369f86](https://github.com/Muratovnik/tolmach/commit/e369f86345102c71f9c097556370c6c2bb241f8e))
- **Комплекты:** исправлен перевод частей в описаниях Recipe Description Expansion с переносами строк LF и CRLF; цвета, отметки и переносы сохраняются. ([e369f86](https://github.com/Muratovnik/tolmach/commit/e369f86345102c71f9c097556370c6c2bb241f8e))
- **Совместимость:** каталоги сверены с Humanoid Randomizer 1.6.1, Infinity Hammer 1.86.0, World Edit Commands 1.79.0, Network Performance System 1.11.1 и Adventure Backpacks 2.2.4. ([e369f86](https://github.com/Muratovnik/tolmach/commit/e369f86345102c71f9c097556370c6c2bb241f8e))

## [0.6.1](https://github.com/Muratovnik/tolmach/compare/v0.6.0...v0.6.1) (2026-09-30)

### Highlights

Исправлены переводы настроек Creature Level and Loot Control, составных подсказок и имён вариантов Humanoid Randomizer. Готовые русские тексты и пользовательские имена питомцев сохраняются. Отчёт загрузки теперь помогает отличить текущий запуск от старого файла на диске.

Обновлены описание пакета, установка, помощь и справочник покрытия. Уточнены ограничения перевода пользовательских надписей, настройки F1 и диагностика. Финальная приёмка с загрузкой мира ещё не выполнена; [границы автоматических проверок](https://github.com/Muratovnik/tolmach/blob/v0.6.1/docs/VALIDATION.md) остаются в силе.

### Bug Fixes

- **CLLC:** названия и описания настроек дополняются независимо: готовый русский текст одного поля не мешает перевести другое и не перезаписывается. ([a3f7e73](https://github.com/Muratovnik/tolmach/commit/a3f7e73658acacfe262be47b53eaa6953b87db49))
- **Подсказки:** фрагменты нескольких каталогов переводятся в одном сообщении без повторной обработки уже переведённого текста. ([fbf3651](https://github.com/Muratovnik/tolmach/commit/fbf365134895711b750fae23aea8b994bd37780b))
- **Humanoid Randomizer:** шаблоны имён ограничены существами этого мода, включая варианты без компонента рандомизатора и стандартные имена приручаемых существ. Пользовательские переименования сохраняются. При неизвестном игровом API имя остаётся без глобального запасного перевода. ([2f3bed0](https://github.com/Muratovnik/tolmach/commit/2f3bed0ae6be2b5db87770c4d57ffe59f1a1e011))
- **Диагностика:** отчёт различает запуск, отключение, отсутствие каталогов, ошибку и завершение работы; идентификатор сеанса связывает его с текущим журналом. ([f357bd1](https://github.com/Muratovnik/tolmach/commit/f357bd16f2147defc9ca45bb6b362e884fdefe76))

## [0.6.0](https://github.com/Muratovnik/tolmach/compare/v0.2.0...v0.6.0) (2026-09-29)

### Highlights

Первый выпуск на Thunderstore. После 0.2.0 пакет расширен с 37 до **87 модов** и дополнен 142 звуковыми субтитрами Valheim 1.0.16. Другой русификатор не является обязательной зависимостью. Объём перевода различается: от основных окон и предметов до отдельных сообщений о несовпадении версий.

**Новые переводы.** Добавлены Creature Level and Loot Control, Social System, Armory от Therzie, моды Balrond, Odin's Steelworks, VNEI, Inventory Slots и другие. CLLC получил русские названия существ с эффектами, сообщения и настройки F1; Social System — друзей, группы, приглашения, личные сообщения и проверку готовности. [Полный список и покрытие](docs/COVERAGE.md).

**Предметы и подсказки.** Расширены Shipyard, More World Locations, Plant Everything, Azu Auto Store и Azu Crafty Boxes. Recipe Description Expansion показывает части и названия комплектов как в игре, вместо внутренних идентификаторов. В Equipment and Quick Slots переведены «Плечи» и «Оберег», в Take All Cooked — стандартная подсказка «Взять все готовое». В Missing Pieces исправлены три строки собственного русского перевода.

**Термины.** Названия согласованы с предметами и контекстом модов, а не только с одинаковыми английскими словами. В VNEI остаются «Рецепты» и «Все станции», в Gold Bars — «Небольшая кучка монет», в Shipyard — «Просмоленная лестница 2 м», в Viking NPC — «Хозяин». Сохранены написание и обозначения единиц, принятые в локализации игры.

**Совместимость.** Несовпадение версии мода больше не отключает все его адресные переводы по умолчанию: Tolmach пробует известные строки. Режим `Compatibility.OnlyAuditedVersions = true` оставляет для других версий только словарные переводы. Старую настройку `AllowOtherVersions` можно удалить. После смены языка перезапустите игру: некоторые моды создают подписи при запуске.

**Границы выпуска.** Не переведены консольная справка инструментов JereKuusela, технические имена инструментов Infinity Hammer и окно ConditionalConfigSync. Наличие каталога не подтверждает каждый экран: игровая приёмка финальной 0.6.0 в сохранённых протоколах не отмечена выполненной. [Проверки и их ограничения](docs/VALIDATION.md).

### Features

- Добавлены Social System и ещё 18 каталогов; исправлены строки Missing Pieces и названия комплектов Recipe Description Expansion. ([ea3e9ac](https://github.com/Muratovnik/tolmach/commit/ea3e9acb683610cc2a08d3ba6ac0f09e4394291e))
- Адресные адаптеры могут работать на версиях модов, отличающихся от проверенных. ([ea3e9ac](https://github.com/Muratovnik/tolmach/commit/ea3e9acb683610cc2a08d3ba6ac0f09e4394291e))
- Добавлены таблица и адаптер Creature Level and Loot Control. ([a445acb](https://github.com/Muratovnik/tolmach/commit/a445acb859b9be2d236c1a50f3268b345969c7c2))
- Добавлены 25 каталогов модов, включая Balrond, VNEI, Odin's Steelworks и Inventory Slots. ([09ab47d](https://github.com/Muratovnik/tolmach/commit/09ab47d2a158376cbf1beac7a5e796624ed34ed7))
- Добавлены пять каталогов, звуковые субтитры игры и перевод строк, которые моды хранят в объектах. ([66b5328](https://github.com/Muratovnik/tolmach/commit/66b5328288b0237753a84558834e0280c67df57f))
- Добавлен перевод стандартного текста настройки в месте его показа, без изменения файла конфигурации. ([7c8df24](https://github.com/Muratovnik/tolmach/commit/7c8df24445da7e62202011e8af17ce923e6abe56))
- Загрузчик и валидатор отклоняют каталоги с неправильными типами и противоречащими переводами. ([f48a3d5](https://github.com/Muratovnik/tolmach/commit/f48a3d5871023cd5a67846e5694375b3efebd2c8)) ([87813bd](https://github.com/Muratovnik/tolmach/commit/87813bd7bdf52ecf8ce9328a61fc519415db18eb))

### Bug Fixes

- Методы с неподдерживаемыми обработчиками исключений не пересобираются Harmony; доступные вызовы показа переводятся отдельно с проверкой вызывающего метода. ([ea3e9ac](https://github.com/Muratovnik/tolmach/commit/ea3e9acb683610cc2a08d3ba6ac0f09e4394291e))
- У перегруженных методов патчится только тело, содержащее нужную строку. ([5145688](https://github.com/Muratovnik/tolmach/commit/5145688530e0f4967f8e63facf61a1c245ac49fa))
- Исправлены переводы предметов, для которых одинаковое английское слово обозначало разные объекты. ([c1ecc3b](https://github.com/Muratovnik/tolmach/commit/c1ecc3b939bcc7e4fdac4ecb3666d5f6cf8c88d5))
- Восстановлены пропущенные строки и исправлены подписи, найденные при проверке ранней сборки в игре. ([0a2c5df](https://github.com/Muratovnik/tolmach/commit/0a2c5dffac0c6d047a94108bc97527b717c2c41a)) ([22cb6a4](https://github.com/Muratovnik/tolmach/commit/22cb6a480f91d3c721def5739b8108553c62749f))
- Каталоги получили префикс `tolmach-`, чтобы встроенные менеджеры локализации других модов не принимали их за собственные файлы. ([69dd148](https://github.com/Muratovnik/tolmach/commit/69dd148e8130679c27329439d7659aed4ce74500))
- Проверка пакета декодирует иконку, а не доверяет только заголовку PNG. ([d585efd](https://github.com/Muratovnik/tolmach/commit/d585efd9b33d247c00728506826e54aeae0f7752))

## 0.2.0 — новое имя: Tolmach

Первый публичный выпуск под именем **Tolmach**. Переводы и поведение 37 каталогов не менялись относительно локальной 0.1.3.

Идентификатор плагина — `muratovnik.tolmach`, DLL — `Tolmach.dll`, настройки — `BepInEx/config/muratovnik.tolmach.cfg`, отчёт — `BepInEx/config/Tolmach.runtime.txt`.

Если установлен прежний локальный **ValheimRussianPack**, удалите его перед установкой Tolmach: идентификаторы разные, и иначе загрузятся оба плагина. Настройки старого пакета автоматически не переносятся.

## История разработки до публичного выпуска

Версии 0.1.x и промежуточные этапы между 0.2.0 и 0.6.0 описаны в [прежней редакции журнала](https://github.com/Muratovnik/tolmach/blob/446be1f93ca2137f7d64ee0ab6686666418b9992/CHANGELOG.md). Она сохраняет технические детали и отменённые промежуточные решения; окончательный результат 0.6.0 приведён выше.
