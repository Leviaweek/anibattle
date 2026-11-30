---
type: table
project: anibattle
status: draft
storage: postgres
owner_service: "[[svc-battle]]"
aliases:
  - BattlePools
created: 2026-11-18
tags:
  - table
  - battles
---

# tbl-battle-pools

## Назначение
Пул персонажей конкретного баттла и их локальный (кэшированный) рейтинг `CachedElo` внутри этого баттла.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |
| `BattleId` | `uuid` | ✗ | — | FK → [[tbl-battles]].`Id` |
| `CharacterId` | `uuid` | ✗ | — | FK → [[tbl-characters]].`Id` |
| `CachedElo` | `double precision` | ✗ | `1000.0` | Локальный Elo персонажа в рамках баттла *(добавлен в миграции `2d1fcd4fa383`)* |

## Ключи и ограничения
- **PK:** `Id`
- **FK:** `BattleId → [[tbl-battles]].Id` (`ON DELETE RESTRICT`)
- **FK:** `CharacterId → [[tbl-characters]].Id` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск записи по ID |
| `ix_BattlePools_BattleId` | `BattleId` | btree | Выборка пула персонажей для конкретного баттла *(добавлен в миграции `0262409ef150`)* |

## Кто использует
- Владеет / пишет: [[svc-battle]]
- Читает: [[get-battle]]
