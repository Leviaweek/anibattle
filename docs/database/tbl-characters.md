---
type: table
project: anibattle
status: draft
storage: postgres
owner_service:
aliases:
  - Characters
created: 2026-11-18
tags:
  - table
---

# tbl-characters

## Назначение
Персонажи, участвующие в баттлах, с их глобальным рейтингом Elo и счётчиком сыгранных баттлов.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |
| `Name` | `text` | ✗ | — | Имя персонажа |
| `Elo` | `double precision` | ✗ | `1500.0` | Глобальный рейтинг Elo |
| `BattleCount` | `int` | ✗ | `0` | Количество завершённых баттлов |
| `AnimeId` | `uuid` | ✗ | — | FK → [tbl-anime](tbl-anime.md).`Id` |

## Ключи и ограничения
- **PK:** `Id`
- **FK:** `AnimeId` → [tbl-anime](tbl-anime.md).`Id` (`ON DELETE RESTRICT`)
- **Внешние ссылки на таблицу:** [tbl-character-cards](tbl-character-cards.md).`CharacterId`, [tbl-battle-pools](tbl-battle-pools.md).`CharacterId`, [tbl-battle-matches](tbl-battle-matches.md).`WinnerId`, [tbl-battle-matches](tbl-battle-matches.md).`LoserId` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск персонажа по ID |

## Кто использует
- Читает: [svc-battle](../services/svc-battle.md)
