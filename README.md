![Книга рун «Толмач» у фьорда с драккаром](docs/images/banner.jpg)

<div align="center">

# Tolmach

Русский перевод для модов Valheim и звуковых субтитров игры.

[![Release](https://img.shields.io/github/v/release/Muratovnik/tolmach?style=flat-square&color=blue)](https://github.com/Muratovnik/tolmach/releases)
[![GitHub downloads](https://img.shields.io/github/downloads/Muratovnik/tolmach/total?style=flat-square&color=blue&label=GitHub%20downloads)](https://github.com/Muratovnik/tolmach/releases)
[![Thunderstore downloads](https://img.shields.io/thunderstore/dt/Muratovnik/Tolmach?style=flat-square&color=blue&label=Thunderstore%20downloads)](https://thunderstore.io/c/valheim/p/Muratovnik/Tolmach/versions/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

[Что переведено](docs/COVERAGE.md) · [Установка](#установка) · [Документация](#документация) · [Сообщить об ошибке](https://github.com/Muratovnik/tolmach/issues/new)

</div>

## English overview

Tolmach is a client-side Russian translation pack for Valheim mods and the base game's sound subtitles. Check the [coverage table](docs/COVERAGE.md) for translated screens and the mod versions used to verify source strings, or see the [installation guide in Russian](docs/INSTALLATION.md). Tolmach is maintained by Nikolai Muratov.

## Возможности

Tolmach переводит интерфейс, подсказки, сообщения и названия в поддерживаемых модах. Например, в Equipment and Quick Slots слоты **Shoulders** и **Trinket** подписаны **«Плечи»** и **«Оберег»**. Для самой Valheim пакет добавляет русские звуковые субтитры и полные русские названия идолов. Если у мода уже есть русский перевод, Tolmach обычно дополняет его.

В [таблице покрытия](docs/COVERAGE.md) указаны переведённые разделы и версии модов, по которым сверяли исходные строки. Игровые проверки перечислены [отдельно](docs/VALIDATION.md). В других версиях новые или изменённые строки могут остаться на английском.

## Установка

**Через Gale или r2modman.** Найдите Tolmach в каталоге менеджера и установите в нужный профиль Valheim. Менеджер добавит зависимости BepInExPack_Valheim и JsonDotNET.

**Из архива GitHub.** Скачайте `Muratovnik-Tolmach-<версия>.zip` из [релизов](https://github.com/Muratovnik/tolmach/releases). Выберите способ:

- [Импорт в Gale](docs/INSTALLATION.md#импорт-в-менеджер). В нужном профиле откройте «Импорт» → «…локальный мод», укажите ZIP и проверьте, что Tolmach и его зависимости включены.
- [Ручная установка](docs/INSTALLATION.md#копирование-файлов-вручную). Установите BepInExPack_Valheim и JsonDotNET, затем скопируйте содержимое папки `plugins` из ZIP в `BepInEx/plugins/Tolmach` выбранного профиля. Папка `catalog` должна лежать рядом с `Tolmach.dll`.

Tolmach нужен только у игрока. Переводимые моды устанавливаются отдельно. Перед обновлением или ручной установкой закройте игру.

## Первый запуск

Запустите Valheim из профиля с включённым Tolmach. Выберите русский язык в настройках игры и перезапустите её, если сменили язык. Перевод применяется автоматически.

- **Без дополнительных модов.** Войдите в мир и наведите курсор на еду в инвентаре. В подсказке ищите «ОЗ/тик» и длительность на русском, например «25 мин 30 с».
- **С модом.** Включите нужный мод в том же профиле и откройте экран из [таблицы покрытия](docs/COVERAGE.md). Например, с Equipment and Quick Slots в инвентаре появятся подписи «Плечи» и «Оберег».

Если текст остался английским, проверьте профиль и язык, а для перевода мода сверьте его версию и нужный экран с таблицей. Затем откройте [диагностику](docs/INSTALLATION.md#диагностика).

## Документация

| Для кого | Документ | Задача |
| --- | --- | --- |
| Игрок | [Покрытие](docs/COVERAGE.md) | Найти переведённые части конкретного мода и сверенную версию. |
| Игрок | [Карточка пакета](package/README.md) | Посмотреть список модов и изменить настройки Tolmach. |
| Игрок | [Установка и диагностика](docs/INSTALLATION.md) | Импортировать ZIP, удалить пакет или разобраться с отчётом. |
| Автор перевода | [Источники и правила перевода](docs/SOURCES.md) | Найти основание строки и сохранить её смысл и служебные параметры. |
| Разработчик | [Сборка и выпуск](docs/BUILD.md) | Проверить изменение и собрать пакет из исходников. |
| Разработчик | [Проверки до запуска](docs/EARLY-CHECKS.md) | Использовать анализаторы и контракты игровых API. |
| Разработчик | [Архитектура](docs/ARCHITECTURE.md) | Выбрать механизм перевода и понять его границы. |
| Проверяющий сборку | [Статус проверки](docs/VALIDATION.md) и [приёмка в игре](docs/RUNTIME-CHECKLIST.md) | Отличить выполненные проверки от сценариев, которые ещё нужно пройти. |

Изменения по версиям перечислены в [CHANGELOG](CHANGELOG.md).

## Ограничения

Tolmach меняет отображаемый текст. Сохранения, рецепты и настройки других модов остаются прежними. Консольные команды, технические идентификаторы и произвольные значения в конфигурациях не переводятся. В Configuration Manager переведён сам интерфейс, а среди параметров модов — поддерживаемые настройки Creature Level and Loot Control.

Стандартные метки карты и перевод отдельных модов можно отключить в [настройках Tolmach](package/README.md#настройки). Остальные особенности, включая совпадения с пользовательскими надписями и язык сообщений в сетевой игре, описаны в [таблице покрытия](docs/COVERAGE.md#исключения-и-ограничения).

## Участие в разработке

Нашли английский текст или неудачную формулировку? [Сообщите об ошибке](https://github.com/Muratovnik/tolmach/issues/new): укажите мод и его версию, место появления текста и приложите скриншот либо полную строку. Отчёт Tolmach полезен для диагностики, но для замечания о формулировке не обязателен.

Для изменения каталогов или кода начните с [руководства по сборке](docs/BUILD.md). В PR укажите выполненные проверки и оставшиеся игровые сценарии.

## Благодарности

«Толмач» — старинное слово со значением «переводчик». Пакет вдохновлён [ObeliskRU](https://thunderstore.io/c/valheim/p/DragonMotion/ObeliskRU/).

## Лицензия

[MIT](LICENSE).
