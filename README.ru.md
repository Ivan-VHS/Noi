<div align="center">
<p align="center"><img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" /></p>
<p align="center"><img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" /> <img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" /></p>

# Noi — офлайн-видеоплеер и среда разработки визуального образа

**Просматривайте материал, создавайте визуальный стиль и сохраняйте весь процесс локально.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Desktop-Python%20%2B%20Tk-171717?style=for-the-badge" alt="Настольная среда Python Tk" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-f0c94a?style=for-the-badge" alt="FFmpeg и FFplay" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="Нативный помощник C++20" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="Четыре языка" />
</div>

Noi — офлайн-среда для просмотра видеоматериала и разработки целостного визуального образа. Текущий настольный интерфейс использует Python, Tk/ttk и Canvas; локальное воспроизведение видео обеспечивает FFplay/FFmpeg. Нативный помощник на C++20 поддерживает отдельные операции с таймкодом, ключевыми кадрами и анализом изображений.

## Визуальный процесс

- **Player:** локальное воспроизведение на полноэкранной поверхности 16:9 с контекстными элементами управления.
- **Image:** просмотр изображений и инструменты визуального анализа.
- **Look:** локальная библиотека из 150 LUT в 15 категориях.
- **Lens:** 27 оптических профилей для визуального сравнения и разработки образа.
- **Motion:** инструменты и справочные материалы для анализа движения.
- **Tools:** локальные утилиты просмотра и data-only пакеты модификаций.
- **Command Deck:** нажмите **Ctrl+K**, чтобы искать действия приложения и локальные каталоги.

## Сфокусированный локальный процесс

Откройте локальное медиа → просмотрите его в Player → изучите изображения и оптические профили → примените образ из локальной библиотеки → найдите инструменты через Command Deck → храните рабочие данные локально.

## Требования

- Python 3.10 или новее.
- Pillow 10.4 или новее.
- FFplay из FFmpeg в `PATH`.
- Настольная среда с поддержкой Tk/ttk.

Репозиторий поддерживает исходные рабочие процессы Windows и Linux. Активный интерфейс построен на Tk/ttk и Canvas; это пока не завершённый настольный рендерер на C++23/Vulkan.

## Быстрый старт

После чистого клонирования:

```bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

## Проверка установки

```bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
```

## Граница офлайн-режима

Воспроизведение и визуальные ресурсы рассчитаны на локальную работу. Наличие необязательных интеграций или будущих направлений разработки не означает, что медиа загружаются в сеть или что каждый предлагаемый рендерер уже реализован. Текущий интерфейс и стек воспроизведения описаны выше.

## Документация

- [Статус сборки и выпуска](BUILD_STATUS.md)
- [Матрица возможностей](FEATURE_MATRIX.md)
- [Архитектура](ARCHITECTURE.md)
- [Визуальный атлас справки](VISUAL_HELP_ATLAS.md)
- [Безопасность](SECURITY.md)
- [Участие в разработке](CONTRIBUTING.md)
- [Лицензия](LICENSE)

## Ведущий проекта

[ Ivan-VHS ](https://github.com/Ivan-VHS)
