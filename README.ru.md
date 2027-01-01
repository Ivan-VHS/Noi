<!-- Noi README · Русский · top-tier repository identity v1 -->
<div align="center">
# Noi — локальный видеоплеер и рабочая станция визуального look development

**Просматривайте материал. Формируйте визуальный стиль. Сохраняйте весь процесс локальным.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Workflow-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper workflow and native media host" />
<img src="https://img.shields.io/badge/Playback-FFmpeg%20%2F%20FFplay-d4af37?style=for-the-badge" alt="FFmpeg and FFplay playback" />
<img src="https://img.shields.io/badge/Native%20helper-C%2B%2B20-171717?style=for-the-badge" alt="C++20 media helper" />
</div>

## Обзор

Noi — медиастанция с приоритетом офлайн-работы. Модули Reaper .rpr отвечают за процессы приложения, политику look development, состояние просмотра и оркестрацию инструментов; нативное медиаядро C++20 и провайдеры FFmpeg/FFplay отвечают за анализ кадров и воспроизведение. Устаревший совместимый настольный хост является переходным компонентом, а не целевой средой исполнения.

## Возможности рабочей станции

- Player: локальное воспроизведение видео на полноэкранной сцене 16:9 с контекстными элементами управления.
- Image: просмотр изображений и инструменты визуального анализа.
- Look: локальная библиотека из 150 LUT в 15 категориях.
- Lens: 27 оптических профилей для визуального сравнения и look development.
- Motion: инструменты и справочные материалы для анализа движения.
- Tools: локальные утилиты просмотра и пакеты модификаций только с данными.
- Command Deck: нажмите Ctrl+K, чтобы искать действия приложения и локальные каталоги.

## Процесс локального просмотра

Открыть локальное медиа → просмотреть на сцене Player → изучить изображение и оптические профили → применить вид из локальной библиотеки → перейти к инструментам через Command Deck → сохранить работу в локальных данных проекта.

## Быстрый старт

Для процессов .rpr требуется CLI/runtime Reaper. Для локального воспроизведения FFplay из FFmpeg должен быть доступен в PATH. Для отображения нужен поддерживаемый нативный настольный хост. Поддерживаются процессы сборки из исходников для Windows и Linux.

```bash
reaper app.rpr
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Требования

- Reaper CLI/runtime for application workflows.
- FFplay from FFmpeg on PATH for local playback.
- A supported native desktop host for presentation.

## Границы офлайн-работы

Воспроизведение и визуальные ресурсы предназначены для локальной работы. Необязательные интеграции и будущие направления не означают, что медиа загружается в сеть или что каждый предлагаемый рендерер уже реализован. Текущий интерфейс и стек воспроизведения описаны в этом документе.

## Распределение ответственности

Reaper отвечает за процессы рабочей станции, политику look development, состояние просмотра и оркестрацию инструментов. C++20 и FFmpeg/FFplay отвечают за определённую границу анализа медиа/кадров и воспроизведения. Нативное настольное представление относится к ответственности хоста.

## Документация

- [Build and release status](docs/BUILD_STATUS.md)
- [Feature matrix](docs/FEATURE_MATRIX.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Visual Help Atlas](docs/VISUAL_HELP_ATLAS.md)
- [Security](docs/SECURITY.md)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## Проверка

```bash
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
reaper app.rpr --self-check
reaper reaper/tests/portfolio_adoption_v1_tests.rpr
```

## Участие и лицензия

Contributions should preserve offline-first behavior and the documented division between Reaper workflows and the native media boundary. See [CONTRIBUTING.md](docs/CONTRIBUTING.md), [SECURITY.md](docs/SECURITY.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Local media remains local; the documented playback stack is distinct from planned or optional integrations.</sub>
