---
type: table
project: anibattle
status: draft
storage: postgres
owner_service:
aliases:
  - CharacterCards
created: 2026-11-18
tags:
  - table
---

# tbl-character-cards

## Назначение
Связующая таблица (M:N) между персонажами и карточками изображений.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |
| `CardId` | `uuid` | ✗ | — | FK → [tbl-cards](tbl-cards.md).`Id` |
| `CharacterId` | `uuid` | ✗ | — | FK → [tbl-characters](tbl-characters.md).`Id` |

## Ключи и ограничения
- **PK:** `Id`
- **FK:** `CardId` → [tbl-cards](tbl-cards.md).`Id` (`ON DELETE RESTRICT`)
- **FK:** `CharacterId` → [tbl-characters](tbl-characters.md).`Id` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск связи по ID |
