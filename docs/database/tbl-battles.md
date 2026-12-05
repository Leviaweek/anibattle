---
type: table
project: anibattle
status: draft
storage: postgres
owner_service: svc-battle
aliases:
  - Battles
created: 2026-11-18
tags:
  - table
  - battles
---

# tbl-battles

## Назначение
Корневая таблица баттлов: хранит время создания, завершения и количество сыгранных раундов.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |
| `CreatedAt` | `timestamptz` | ✗ | — | Время создания баттла |
| `ResolvedAt` | `timestamptz` | ✓ | `NULL` | Время завершения (`NULL` = баттл активен) |
| `RoundCount` | `int` | ✗ | `0` | Счётчик сыгранных раундов |

## Ключи и ограничения
- **PK:** `Id`
- **Внешние ссылки на таблицу:** [tbl-battle-pools](tbl-battle-pools.md).`BattleId`, [tbl-battle-matches](tbl-battle-matches.md).`BattleId` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск баттла по ID (`GET /api/battle/{id}`) |

## Кто использует
- Владеет / пишет: [svc-battle](../services/svc-battle.md)
- Читает: [get-battle](../api/get-battle.md)
