---
type: endpoint
project: anibattle
status: draft
created: 2026-11-26
tags:
  - endpoint
service: svc-battle
---

# get-pair


**Назначение:** Получение пары персонажей внутри битвы

## URL

`GET /api/battle/{id}/pair`

## Path variables

| Поле | Тип  | Описание |
| ---- | ---- | -------- |
| id   | uuid |          |


## Responses

| Код   | Когда | Тело                                         |
| ----- | ----- | -------------------------------------------- |
| `200` |       | `{ character1Id: uuid, character2Id: uuid }` |
| `404` |       | `{ "detail": str }`                          |

## Затрагивает

- Модуль: [[svc-battle]]

- Читает: [[tbl-battles]], [[tbl-battle-pools]], [[tbl-battle-matches]]