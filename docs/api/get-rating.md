---
type: endpoint
project: anibattle
status: draft
created: 2026-12-05
tags:
  - endpoint
service: svc-battle
---

# get-rating


**Назначение:** Получение итогового рейтинга завершённого боя

## URL

`GET /api/battle/{id}/rating`

## Path variables

| Поле | Тип  | Описание |
| ---- | ---- | -------- |
| id   | UUID |          |


## Responses

| Код   | Когда            | Тело                                              |
| ----- | ---------------- | ------------------------------------------------- |
| `200` |                  |                                                   |
| `400` | Батл не закончен | `{ "detail": "The battle is not finished yet." }` |
| `404` |                  | `{ "detail": "Battle not found" }`                |
### 200 response body
```ts
{
	ratings: {
		characterId: uuid;
		name: string;
		localElo: float;
		globalDelta: float;
		wins: int;
		losses: int;
		buchholz: float;
		sonnebornBerger: float;
	}[];
}
```
## Затрагивает

- Модуль: [svc-battle](../services/svc-battle.md)

- Читает: [tbl-battles](../database/tbl-battles.md), [tbl-battle-pools](../database/tbl-battle-pools.md), [tbl-battle-matches](../database/tbl-battle-matches.md)
