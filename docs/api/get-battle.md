---
type: endpoint
project: anibattle
status: draft
created: 2026-11-18
tags:
  - endpoint
service: svc-battle
---

# get-battle


## URL

`GET /api/battle/{id}`

## Path variables

| Поле | Тип  | Описание |
| ---- | ---- | -------- |
| id   | uuid |          |


## Responses

| Код   | Когда           | Тело                                                                                  |
| ----- | --------------- | ------------------------------------------------------------------------------------- |
| `200` |                 | `{ battle_id: uuid, round_count: int, resolved_at datetime \| none, character_pool }` |
| `404` | Баттл не найден | `{ "detail": str }`                                                                   |


## Затрагивает

- Модуль: [[svc-battle]]

- Читает: [[tbl-]]