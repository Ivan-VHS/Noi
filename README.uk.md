<div align="center">
<p align="center"><img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" /></p>
<p align="center"><img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" /> <img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" /></p>

# Noi — офлайн-відеопрогравач і середовище розробки візуального образу

**Переглядайте матеріал, створюйте візуальний стиль і зберігайте весь процес локально.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Desktop-Python%20%2B%20Tk-171717?style=for-the-badge" alt="Настільне середовище Python Tk" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-f0c94a?style=for-the-badge" alt="FFmpeg і FFplay" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="Нативний помічник C++20" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="Чотири мови" />
</div>

Noi — офлайн-середовище для перегляду відеоматеріалу та розробки цілісного візуального образу. Поточний настільний інтерфейс використовує Python, Tk/ttk і Canvas; локальне відтворення відео забезпечує FFplay/FFmpeg. Нативний помічник на C++20 підтримує окремі операції з таймкодом, ключовими кадрами й аналізом зображень.

## Візуальний процес

- **Player:** локальне відтворення на повноекранній поверхні 16:9 із контекстними елементами керування.
- **Image:** перегляд зображень та інструменти візуального аналізу.
- **Look:** локальна бібліотека зі 150 LUT у 15 категоріях.
- **Lens:** 27 оптичних профілів для візуального порівняння та розробки образу.
- **Motion:** інструменти й довідкові матеріали для аналізу руху.
- **Tools:** локальні утиліти перегляду та data-only пакети модифікацій.
- **Command Deck:** натисніть **Ctrl+K**, щоб шукати дії програми й локальні каталоги.

## Сфокусований локальний процес

Відкрийте локальне медіа → перегляньте його в Player → вивчіть зображення й оптичні профілі → застосуйте образ із локальної бібліотеки → знайдіть інструменти через Command Deck → зберігайте робочі дані локально.

## Вимоги

- Python 3.10 або новіший.
- Pillow 10.4 або новіший.
- FFplay з FFmpeg у `PATH`.
- Настільне середовище з підтримкою Tk/ttk.

Репозиторій підтримує вихідні робочі процеси Windows і Linux. Активний інтерфейс побудовано на Tk/ttk та Canvas; це ще не завершений настільний рендерер на C++23/Vulkan.

## Швидкий старт

Після чистого клонування:

```bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

## Перевірка встановлення

```bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

## Межа офлайн-режиму

Відтворення та візуальні ресурси призначені для локальної роботи. Наявність необов’язкових інтеграцій або майбутніх напрямів розробки не означає, що медіа завантажуються в мережу чи що кожен запропонований рендерер уже реалізовано. Поточний інтерфейс і стек відтворення описані вище.

## Документація

- [Стан збирання та випуску](BUILD_STATUS.md)
- [Матриця можливостей](FEATURE_MATRIX.md)
- [Архітектура](ARCHITECTURE.md)
- [Візуальний атлас довідки](VISUAL_HELP_ATLAS.md)
- [Безпека](SECURITY.md)
- [Участь у розробці](CONTRIBUTING.md)
- [Ліцензія](LICENSE)

## Керівник проєкту

[ Ivan-VHS ](https://github.com/Ivan-VHS)
