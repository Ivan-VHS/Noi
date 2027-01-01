# Noi — Sovereign Roadmap 2027.1

**Срез единого портфельного плана.** Самостоятельной дорожной картой этот файл не является.  
**Канонический источник:** [Ivan-VHS/Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
**Машинный реестр:** [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
**Локальная привязка:** sovereign-roadmap.binding.v1.json  
**Версия:** 2027.1 · **Репозиторий:** Ivan-VHS/Noi

## Назначение и границы

**Роль:** Offline-first media player and visual look-development workstation.  
**Фокус:** Native video playback, local image review, LUT/lens look-development and offline workbench.

- Keep local media operations offline-first and bounded.
- FFmpeg providers must have explicit timeout, output, memory and cancellation behavior.
- Do not duplicate DIND editorial/storyboard planning or VentuSample audio production.
- Preserve local catalog provenance and non-destructive media handling.

## Порядок портфеля

- **S0:** единая инвентаризация, владение, binding и консолидация документов.
- **S1:** семантика и toolchain Reaper.
- **S2:** типизированные межрепозиторные контракты и безопасная автоматизация.
- **S3:** нативная система, hardware и evidence.
- **S4:** исследовательские и производственные workbenches.
- **S5:** игровой движок и игра-клиент.
- **S6:** релизы, совместимость и независимая проверка.

Локальный список ниже показывает только задачи-владельцы этого репозитория. Зависимости и статусы синхронизируются с каноническим JSON. Нельзя переупорядочивать задачи локально или считать зависимость выполненной без receipt.

## Задачи репозитория

### NOI-001 — Harden native local playback and FFmpeg provider boundary
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** нет  
**Приёмка:** malformed media, seek, stop, EOF and decoder cleanup tests

### NOI-002 — Make LUT/lens/image catalogs versioned and local-first
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** NOI-001  
**Приёмка:** catalog provenance, lookup and import validation

### NOI-003 — Bound decode/cache/resource handling and recovery
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** NOI-001  
**Приёмка:** memory, duration, frame and cancellation stress tests

### NOI-004 — Finish accessible review shell and offline packaging
**Фаза:** S6 · **Статус:** planned  
**Зависимости:** NOI-002, NOI-003  
**Приёмка:** keyboard navigation, scaling, media smoke tests and offline install

## Критерий завершения

Статус **verified** допустим только при наличии результата реализации на точном commit, свежих успешных обязательных checks и artifact/test evidence с SHA-256. Отсутствующие или устаревшие данные не являются PASS.

## Исполнение

Reaper формирует порядок и проверяет условия. Реализация производится в этом репозитории его нативными инструментами и языками. До прохождения S2 удалённое автономное изменение репозитория запрещено; локальные изменения — только на чистой topic branch с явным подтверждением, ограниченными путями и восстановлением.
