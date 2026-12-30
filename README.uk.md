# Noi: офлайн-відеоплеєр і робоче середовище візуального оформлення

> Локальний desktop-застосунок для відтворення відео, візуального перегляду, налаштування вигляду зображення, профілів об'єктивів та інструментів роботи з рухом.

[English](README.md) · **Українська** · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Можливості
- Офлайн-відтворення відео через FFplay/FFmpeg.
- Повноекранна сцена 16:9 із плаваючими timeline, транспортом і контекстними панелями.
- Робочі області Player, Image, Look, Lens, Motion і Tools.
- Локальні ресурси оформлення зображення: 150 LUT у 15 категоріях.
- Ресурси об'єктивів і зображення, зокрема 27 оптичних профілів.
- Безпечні data-only пакети модифікацій і локальні інструменти перегляду.
- Допоміжний модуль C++20 для окремих операцій із таймкодом, keyframe та аналізом зображення.

## Вимоги
- Python 3.10 або новіший.
- Pillow 10.4 або новіший.
- FFplay з FFmpeg у PATH для відтворення медіа.
- Desktop-середовище з підтримкою Tk/ttk.

Репозиторій підтримує Windows і Linux. Активний інтерфейс побудовано на Tk/ttk та Canvas, відтворення — через FFplay/SDL.

## Швидкий запуск із чистого checkout
~~~bash
python scripts/generate_looks.py
python scripts/generate_mods.py
python scripts/prepare_assets.py
python -m pip install -e ".[test]"
python -m noi
~~~

## Перевірка
~~~bash
python -m pytest -q
python scripts/verify_ui_contract.py
python -m noi --self-check
python -m noi --release-check
~~~

Release check окремо повідомляє про відсутні необов'язкові можливості; відсутність локального neural upscaler означає, що AI-масштабування не встановлено й не ввімкнено.

## Межі реалізації
Поточний GUI ще не є завершеним C++23/Vulkan desktop renderer. Нативний допоміжний модуль C++20 доповнює Python/Tk frontend, але не є активним GUI-рендерером. Відтворення використовує локальний FFplay/SDL. Телеметрія й апаратні значення не вигадуються без адаптера вимірювання.

## Документація
- [Стан збирання та релізу](BUILD_STATUS.md)
- [Матриця можливостей](FEATURE_MATRIX.md)
- [Архітектура та реалізація](ARCHITECTURE.md)
- [Безпека](SECURITY.md)

## Участь і ліцензія
Дивіться [CONTRIBUTING.md](CONTRIBUTING.md) та [LICENSE](LICENSE).
