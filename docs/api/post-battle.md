---
type: endpoint
project: anibattle
status: draft
created: 2026-11-18
tags:
  - endpoint
service: svc-battle
---

# post-battle


**Назначение: Публикация батла**

## URL

`POST /api/battle`

## Body

```ts
{
	poolSize: int
}
```


## Responses

| Код   | Когда                                          | Тело                                                                    |
| ----- | ---------------------------------------------- | ----------------------------------------------------------------------- |
| `201` | Успешно                                        |                                                                         |
| `400` | Когда передано нечётный размер пула персонажей | `{ "detail": "The number of characters must be even and at least 2." }` |

### 201 response body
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

- Пишет: [tbl-battles](../database/tbl-battles.md), [tbl-battle-pools](../database/tbl-battle-pools.md)