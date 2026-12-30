# Noi 1.5.2 — CineCore Compact

**Noi** — локальный настольный видеоплеер и среда покадрового просмотра на базе FFplay / FFmpeg.

[Українська](README.uk.md) · [English (US)](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Назначение

Noi объединяет воспроизведение видео, настройку изображения, кинематографические образы и покадровый анализ в одном приложении. Видео остаётся главным элементом интерфейса; инструменты распределены по шести пространствам: **Player**, **Image**, **Look**, **Lens**, **Motion** и **Tools**.

## Возможности версии 1.5.2

- Воспроизведение локальных файлов и поддерживаемых потоков через FFplay / FFmpeg.
- Очередь, перемотка, покадровый шаг, скорость, снимок кадра и полноэкранный режим.
- Выбор аудиодорожек и субтитров, громкость и коррекция A/V-синхронизации.
- Яркость, контраст, насыщенность, резкость, шумоподавление и доступные фильтры FFmpeg.
- **150 LUT** в **15 категориях**, **27 оптических профилей** и **33 безопасные модификации** формата `.noi-mod`.
- Command Deck с 399 зарегистрированными действиями, локальные настройки, метаданные и маркеры просмотра.
- Вспомогательное ядро C++20, контракты Reaper и сценарии упаковки.

## Границы возможностей

FFplay / FFmpeg отвечает за декодирование, вывод видео, аудиовыход и синхронизацию. HDR и аппаратное декодирование зависят от FFmpeg, драйвера, ОС и дисплея. AI-масштабирование требует совместимого локального провайдера; веса моделей в репозиторий не входят. GLSL-файлы — ресурсы будущего композитора, а не активные shader-проходы FFplay. Макеты осциллограмм не являются измеренными waveform/vectorscope/RGB parade. GPU, VRAM, температура и задержка кадра не показываются как факты без реального измерительного адаптера. Оптические профили — стилизованные фильтровые приближения. “666” — кодовое имя, а не стандарт битовой глубины; гарантия FP16 не заявляется.

Оболочка приложения — Tk/ttk, видеоповерхность — FFplay/SDL. Библиотека C++20 выполняет вспомогательные задачи и не является полной заменой GUI.

## Запуск из исходников

Нужны Python 3.10+, Tk и FFmpeg с `ffplay`, `ffmpeg` и желательно `ffprobe` в PATH или `NOI_FFMPEG_DIR`.

### Windows

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe scripts/generate_looks.py
.\.venv\Scripts\python.exe scripts/generate_mods.py
.\.venv\Scripts\python.exe scripts/prepare_assets.py
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m noi
```

### Linux

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
```

Генераторы создают оригинальную библиотеку LUT, shader-ресурсы и data-only модификации. Подготовка копирует контракты и ресурсы в каталог пакета до установки.

## Проверки

```bash
python -m pytest -q
python -m noi --self-check
python -m noi --verify-ui-contract
python -m noi --release-check
python scripts/verify_ui_contract.py
python scripts/verify_gui.py
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

Автоматический статус сборки определяется workflow текущего коммита, а не историческим отчётом.

## Документация

- [Дорожная карта](docs/ROADMAP.md)
- [Архитектура](docs/ARCHITECTURE_2027_RU.md)
- [Матрица возможностей](FEATURE_MATRIX.md)
- [Проверка](docs/VERIFICATION.md)
- [История изменений](CHANGELOG.md)

Noi работает локально и не требует аккаунта, рекламы, аналитики или телеметрии. Модификации принимают только проверяемые JSON-манифесты с ограниченными параметрами. См. `LICENSE`, `THIRD_PARTY_NOTICES.md` и `SECURITY.md`.
