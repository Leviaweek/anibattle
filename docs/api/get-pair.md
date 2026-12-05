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

| Код   | Когда             | Тело                                                    |
| ----- | ----------------- | ------------------------------------------------------- |
| `200` |                   |                                                         |
| `404` |                   | `{ "detail": "Battle not found" }`                      |
| `400` | Батл уже завершён | `{ "detail": "The battle has already been resolved." }` |
### 200 Response Body
```ts
{
	character1Id: uuid;
	character2Id: uuid;
}
```
## Затрагивает

- Модуль: [[svc-battle]]

- Читает: [[tbl-battles]], [[tbl-battle-pools]], [[tbl-battle-matches]]