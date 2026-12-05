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

- Модуль: [svc-battle](../services/svc-battle.md)

- Читает: [tbl-battles](../database/tbl-battles.md), [tbl-battle-pools](../database/tbl-battle-pools.md), [tbl-battle-matches](../database/tbl-battle-matches.md)