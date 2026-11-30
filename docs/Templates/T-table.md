---
type: table
project: <% tp.system.prompt("Проект", "anibattle") %>
status: draft
storage: postgres
owner_service: "[[svc-]]"
aliases: []
created: <% tp.date.now("YYYY-MM-DD") %>
tags:
  - table
---

# <% tp.file.title %>

## Назначение
> Что хранит таблица и какую сущность домена представляет.

## Поля
| Поле | Тип | Null | По умолчанию | Описание |
|---|---|---|---|---|
| `Id` | `uuid` | ✗ | — | PK |

## Ключи и ограничения
- **PK:** `Id`
- **UNIQUE:** 
- **FK:** 
- **Внешние ссылки на таблицу:** 

## Индексы
| Индекс | Поля | Тип | Зачем |
|---|---|---|---|
| PK | `Id` | btree | Поиск по ID |

## Кто использует
- Владеет / пишет: [[svc-]]
- Читает: [[ ]]
