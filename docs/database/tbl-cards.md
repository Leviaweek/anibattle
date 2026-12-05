---
type: table
project: anibattle
status: draft
storage: postgres
owner_service:
aliases:
  - Cards
created: 2026-11-18
tags:
  - table
---

# tbl-cards

## Назначение
Метаданные карточек/изображений персонажей в object storage.

## Поля
| Поле        | Тип           | Null | По умолчанию | Описание                            |
| ----------- | ------------- | ---- | ------------ | ----------------------------------- |
| `Id`        | `uuid`        | ✗    | —            | PK                                  |
| `ObjectKey` | `text`        | ✗    | —            | Уникальный ключ объекта в хранилище |
| `CreatedAt` | `timestamptz` | ✗    | —            | Время создания записи               |

## Ключи и ограничения
- **PK:** `Id`
- **UNIQUE:** `ObjectKey`
- **Внешние ссылки на таблицу:** [tbl-character-cards](tbl-character-cards.md).`CardId` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск карточки по ID |
| UNIQUE | `ObjectKey` | btree | Уникальность ключа в хранилище |
