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

| Код   | Когда | Тело                               |
| ----- | ----- | ---------------------------------- |
| `200` |       |                                    |
| `404` |       | `{ "detail": "Battle not found" }` |

### 200 response body
```ts
{
	battleId: uuid;
	roundCount: int; 
	resolvedAt: datetime | null;
	charactersPool: {
		id: uuid;
		name: string;
		cachedElo: float;
		animeId: uuid;
	}[];
}
```


## Затрагивает

- Модуль: [svc-battle](../services/svc-battle.md)

- Читает: [tbl-battles](../database/tbl-battles.md), [tbl-battle-pools](../database/tbl-battle-pools.md), [tbl-characters](../database/tbl-characters.md)