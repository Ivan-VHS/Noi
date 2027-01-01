# Noi — Sovereign Roadmap 2027.1

**Локальный срез единого портфельного плана; не самостоятельная дорожная карта.**  
Канонический источник: [Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
Машинный реестр: [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
Локальная привязка: [sovereign-roadmap.binding.v1.json](sovereign-roadmap.binding.v1.json)  
Репозиторий: Ivan-VHS/Noi · SHA источника `c34b5f187a8f27f731089bf490698934e52e8b80`

## Роль и границы

**Offline-first media player and visual look-development workstation**  
Native playback, local image review, LUT/lens look development and offline tools.



## Единый порядок фаз

S0 — инвентаризация → S1 — Reaper semantics/toolchain → S2 — безопасная автоматизация и SVG quality gate → S3 — OS/hardware evidence → S4 — research/workbenches → S5 — game engine/game → S6 — releases/independent verification.

## Задачи владельца

### NOI-001 — Harden native local playback and FFmpeg provider boundary
**Фаза:** S4 · **Статус:** planned · **Риск:** medium  
**Зависимости:** нет  
**Приёмка:** malformed media, seek, stop, EOF and decoder cleanup tests

### NOI-002 — Make LUT/lens/image catalogs versioned and local-first
**Фаза:** S4 · **Статус:** planned · **Риск:** medium  
**Зависимости:** NOI-001  
**Приёмка:** catalog provenance, lookup and import validation

### NOI-003 — Bound decode/cache/resource handling and recovery
**Фаза:** S4 · **Статус:** planned · **Риск:** medium  
**Зависимости:** NOI-001  
**Приёмка:** memory, duration, frame and cancellation stress tests

### NOI-004 — Finish accessible review shell and offline packaging
**Фаза:** S6 · **Статус:** planned · **Риск:** medium  
**Зависимости:** NOI-002, NOI-003  
**Приёмка:** keyboard navigation, scaling, media smoke tests and offline install

## Глобальное правило SVG

Каждый SVG во всех репозиториях должен быть не менее 209920 байт (205 × 1024). Файл остаётся валидным, визуальный результат и доступность сохраняются; увеличивать размер бессмысленным padding запрещено. Проверку и критерии ведёт RPR-014 в каноническом реестре.

## Завершение

verified требует реализации на точном commit, свежих обязательных checks и artifact/test evidence с SHA-256. Отсутствующие, пропущенные или устаревшие проверки не считаются PASS. Приоритеты, зависимости и статус меняются только в каноническом реестре Reaper.
