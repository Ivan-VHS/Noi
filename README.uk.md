<!-- Noi README · Українська · top-tier repository identity v1 -->
<div align="center">
<img src="docs/screenshots/01-live-player.png" alt="Noi live video player" width="100%" />
<img src="docs/screenshots/02-look-library.png" alt="Noi visual look library" width="49%" />
<img src="docs/screenshots/03-command-deck.png" alt="Noi command deck" width="49%" />

# Noi — локальний відеопрогравач і робоче середовище візуального look development

**Переглядайте матеріал. Формуйте візуальний стиль. Зберігайте весь процес локальним.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Workflow-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper workflow and native media host" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-d4af37?style=for-the-badge" alt="FFmpeg and FFplay playback" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="C++20 media helper" />
</div>

## Огляд

Noi — медіаробоча станція з пріоритетом офлайн-роботи. Модулі Reaper .rpr відповідають за робочі процеси застосунку, політику look development, стан перегляду й оркестрацію інструментів; нативне медіаядро C++20 та провайдери FFmpeg/FFplay відповідають за аналіз кадрів і відтворення. Застарілий сумісний настільний хост є перехідним компонентом, а не цільовим середовищем виконання.

## Можливості робочої станції

- Player: локальне відтворення відео на повноекранній сцені 16:9 з контекстними елементами керування.
- Image: перегляд зображень та інструменти візуальної перевірки.
- Look: локальна бібліотека зі 150 LUT у 15 категоріях.
- Lens: 27 оптичних профілів для візуального порівняння та look development.
- Motion: інструменти й довідкові матеріали для аналізу руху.
- Tools: локальні утиліти перегляду та пакети модифікацій лише з даними.
- Command Deck: натисніть Ctrl+K, щоб шукати дії застосунку й локальні каталоги.

## Процес локального перегляду

Відкрити локальне медіа → переглянути на сцені Player → дослідити зображення й оптичні профілі → застосувати вигляд із локальної бібліотеки → відкрити інструменти через Command Deck → зберегти роботу в локальних даних проєкту.

## Швидкий старт

Для робочих процесів .rpr потрібен CLI/runtime Reaper. Для локального відтворення FFplay з FFmpeg має бути доступний у PATH. Для відображення потрібен підтримуваний нативний настільний хост. Підтримуються процеси з вихідним кодом для Windows і Linux.

```bash
reaper app.rpr
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Вимоги

- Reaper CLI/runtime for application workflows.
- FFplay from FFmpeg on PATH for local playback.
- A supported native desktop host for presentation.

## Межі офлайн-роботи

Відтворення та візуальні ресурси розраховані на локальну роботу. Необов’язкові інтеграції чи майбутні напрями не означають, що медіа завантажується в мережу або що кожен запланований рендерер уже реалізовано. Поточний інтерфейс і стек відтворення описані в цьому документі.

## Розподіл відповідальності

Reaper відповідає за робочі процеси станції, політику look development, стан перегляду й оркестрацію інструментів. C++20 і FFmpeg/FFplay відповідають за визначену межу аналізу медіа/кадрів та відтворення. Нативне настільне подання належить до відповідальності хоста.

## Документація

- [Build and release status](BUILD_STATUS.md)
- [Feature matrix](FEATURE_MATRIX.md)
- [Architecture](ARCHITECTURE.md)
- [Visual Help Atlas](VISUAL_HELP_ATLAS.md)
- [Security](SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## Перевірка

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Участь і ліцензія

Contributions should preserve offline-first behavior and the documented division between Reaper workflows and the native media boundary. See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Local media remains local; the documented playback stack is distinct from planned or optional integrations.</sub>
