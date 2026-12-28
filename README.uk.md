# Noi 1.5.2 — CineCore Compact

**Noi** — локальний настільний відеоплеєр і середовище покадрового перегляду на базі FFplay / FFmpeg.

[Українська](README.uk.md) · [English (US)](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Призначення

Noi об'єднує відтворення відео, налаштування зображення, кінематографічні образи та покадровий аналіз в одній програмі. Відео залишається головною поверхнею; інструменти згруповані у шість просторів: **Player**, **Image**, **Look**, **Lens**, **Motion** і **Tools**.

## Можливості версії 1.5.2

- Відтворення локальних файлів і підтримуваних потоків через FFplay / FFmpeg.
- Черга, перемотування, покадровий крок, швидкість, знімок кадру та повноекранний режим.
- Вибір аудіо- і субтитрових доріжок, гучність та корекція A/V-синхронізації.
- Яскравість, контраст, насиченість, різкість, шумозаглушення та доступні фільтри FFmpeg.
- **150 LUT** у **15 категоріях**, **27 профілів оптики** та **33 безпечні модифікації** формату `.noi-mod`.
- Command Deck із 399 зареєстрованими діями, локальні налаштування, метадані та маркери перегляду.
- Допоміжне ядро C++20, контракти Reaper і сценарії пакування.

## Межі реалізації

FFplay / FFmpeg відповідає за декодування, показ відео, аудіовихід і синхронізацію. HDR та апаратне декодування залежать від FFmpeg, драйвера, ОС і дисплея. AI-масштабування потребує сумісного локального провайдера; ваги моделей не входять до репозиторію. GLSL-файли — ресурси майбутнього композитора, а не активні shader-проходи FFplay. Макети осцилограм не є виміряними waveform/vectorscope/RGB parade. GPU, VRAM, температура та затримка кадру не показуються як факти без реального адаптера вимірювання. Оптичні профілі є стилістичними фільтровими наближеннями. “666” — кодова назва, а не стандарт бітової глибини; гарантія FP16 не заявляється.

Активна оболонка — Tk/ttk, відеоповерхня — FFplay/SDL. C++20 helper — допоміжна бібліотека, не повна заміна GUI.

## Запуск із вихідного коду

Потрібні Python 3.10+, Tk і FFmpeg із `ffplay`, `ffmpeg` та бажано `ffprobe` у PATH або `NOI_FFMPEG_DIR`.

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

Генератори створюють оригінальні LUT, shader-ресурси та data-only модифікації. Підготовка копіює контракти й матеріали до каталогу пакета перед встановленням.

## Перевірка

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

Статус автоматизованої збірки визначається workflow поточного коміту, а не старим звітом.

## Документація

- [Дорожня карта](docs/ROADMAP.md)
- [Архітектура](docs/ARCHITECTURE_2027_RU.md)
- [Матриця можливостей](FEATURE_MATRIX.md)
- [Перевірка](docs/VERIFICATION.md)
- [Історія змін](CHANGELOG.md)

Noi працює локально й не потребує облікового запису, реклами, аналітики чи телеметрії. Модифікації містять лише перевірювані JSON-маніфести з обмеженими параметрами. Див. `LICENSE`, `THIRD_PARTY_NOTICES.md` і `SECURITY.md`.
