---
type: table
project: anibattle
status: draft
storage: postgres
owner_service: svc-battle
aliases:
  - BattleMatches
created: 2026-11-18
tags:
  - table
  - battles
---

# tbl-battle-matches

## Назначение
История отдельных раундов (матчей) внутри баттла: кто с кем сражался и кто победил.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |
| `BattleId` | `uuid` | ✗ | — | FK → [tbl-battles](tbl-battles.md).`Id` |
| `Round` | `int` | ✗ | — | Номер раунда |
| `WinnerId` | `uuid` | ✗ | — | FK → [tbl-characters](tbl-characters.md).`Id` (победитель) |
| `LoserId` | `uuid` | ✗ | — | FK → [tbl-characters](tbl-characters.md).`Id` (проигравший) |
| `CreatedAt` | `timestamptz` | ✗ | — | Время фиксации выбора |

## Ключи и ограничения
- **PK:** `Id`
- **FK:** `BattleId` → [tbl-battles](tbl-battles.md).`Id` (`ON DELETE RESTRICT`)
- **FK:** `WinnerId` → [tbl-characters](tbl-characters.md).`Id` (`ON DELETE RESTRICT`)
- **FK:** `LoserId` → [tbl-characters](tbl-characters.md).`Id` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск матча по ID |
| `ix_BattleMatches_BattleId` | `BattleId` | btree | Выборка всех матчей конкретного баттла *(добавлен в миграции `0262409ef150`)* |

## Кто использует
- Владеет / пишет: [svc-battle](../services/svc-battle.md)
