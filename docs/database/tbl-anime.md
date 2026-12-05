---
type: table
project: anibattle
status: draft
storage: postgres
owner_service:
aliases:
  - Anime
created: 2026-11-18
tags:
  - table
---

# tbl-anime

## Назначение
Справочник аниме-тайтлов, к которым привязаны персонажи.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |
| `Name` | `text` | ✗ | — | Название аниме (уникальное) |

## Ключи и ограничения
- **PK:** `Id`
- **UNIQUE:** `Name`
- **Внешние ссылки на таблицу:** [tbl-characters](tbl-characters.md).`AnimeId` (`ON DELETE RESTRICT`)

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск по ID |
| UNIQUE | `Name` | btree | Уникальность названия аниме |
