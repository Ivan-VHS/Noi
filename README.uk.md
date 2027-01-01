<!-- Noi README · Українська · top-tier repository identity v1 -->
<!-- Noi / editorial README identity 2027 -->
<div align="center">
<img src="docs/brand/readme-cover-2027.svg" alt="Noi editorial identity cover" width="100%" />
<h1>Noi — локальний відеопрогравач і робоче середовище візуального look development</h1>
<p><strong>Переглядайте матеріал. Формуйте візуальний стиль. Зберігайте весь процес локальним.</strong></p>
<p><a href="README.md">English</a> · <a href="README.uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>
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

- [Build and release status](docs/BUILD_STATUS.md)
- [Feature matrix](docs/FEATURE_MATRIX.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Visual Help Atlas](docs/VISUAL_HELP_ATLAS.md)
- [Security](docs/SECURITY.md)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## Перевірка

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Участь і ліцензія

Contributions should preserve offline-first behavior and the documented division between Reaper workflows and the native media boundary. See [CONTRIBUTING.md](docs/CONTRIBUTING.md), [SECURITY.md](docs/SECURITY.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Local media remains local; the documented playback stack is distinct from planned or optional integrations.</sub>

## Візуальна айдентика та докази

Обкладинка є редакційним бренд-матеріалом, а не скриншотом запущеного медіаплеєра. Кадр має походити з реального локального файлу та конкретної збірки застосунку; слід зафіксувати формат медіа, бекенд відтворення, колірне перетворення й умови захоплення. Прев’ю LUT є зразками бібліотеки, а не доказом обробки конкретного вихідного кадру. Local-first означає, що медіа залишається на контрольованому користувачем хості, якщо окрема документована функція прямо не вказує інше.

---

> 静中见影，简中见真。
