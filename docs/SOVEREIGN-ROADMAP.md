# Noi — Sovereign Roadmap 2027.1

**Локальный срез единого портфельного плана, не самостоятельная дорожная карта.**  
Канонический источник: [Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
Машинный реестр: [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
Локальная привязка: [sovereign-roadmap.binding.v1.json](sovereign-roadmap.binding.v1.json)  
Репозиторий: Ivan-VHS/Noi · SHA источника `cb5c60fa3ab946dc2e64e5469577fb77295b810a`

## Роль и ограничения

**Offline-first media player and visual look-development workstation**  
Native playback, local image review, LUT/lens look development and offline tools.



## Общая очередность

S0 инвентаризация → S1 Reaper semantics/toolchain → S2 безопасная автоматизация → S3 OS/hardware → S4 research/workbenches → S5 engine/game → S6 release/independent verification.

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

## Правило завершения

Статус verified требует реализации на точном commit, свежих успешных обязательных checks и artifact/test evidence с SHA-256. Пропуск, неизвестность или устаревшее подтверждение блокируют продвижение. Менять приоритеты, зависимости и объём можно только в каноническом реестре Reaper.
