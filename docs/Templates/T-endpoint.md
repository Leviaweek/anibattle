---
type: endpoint
project: <% tp.system.prompt("Проект", "anibattle") %>
status: draft
created: <% tp.date.now("YYYY-MM-DD") %>
tags:
  - endpoint
service: <% tp.system.prompt("Сервис", "svc-battle") %>
---

# <% tp.file.title %>


**Назначение:**

**Auth:**

## URL

`METHOD /api/...`

## Path variables

| Поле | Тип | Описание |
|---|---|---|


## Query variables

| Поле | Тип | Обяз. | Описание |
|---|---|---|---|


## Body

```json
{

}
```


## Responses

| Код   | Когда | Тело                  |
| ----- | ----- | --------------------- |
| `200` |       | `{ }`                 |
| `400` |       | `{ "detail": "..." }` |
| `404` |       | `{ "detail": "..." }` |

## Затрагивает

- Модуль: [[svc-]]

- Читает: [[tbl-]]

- Пишет: [[tbl-]]