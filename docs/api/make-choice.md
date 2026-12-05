---
type: endpoint
project: anibattle
status: draft
created: 2026-12-05
tags:
  - endpoint
service: svc-battle
---

# make-choice


**Назначение:** Выбор персонажа из двух предложенный


## URL

`POST /api/battle/{id}/choice`

## Path variables

| Поле | Тип  | Описание |
| ---- | ---- | -------- |
| id   | UUID |          |

## Body

```ts
{
	winnerId: uuid;
}
```

## Responses

| Код   | Когда                                            | Тело                                                                                         |
| ----- | ------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| `204` | Успех                                            | -                                                                                            |
| `400` |                                                  | `{ "detail": "The battle has already been resolved." }`                                      |
| `404` |                                                  | `{ "detail": "Battle not found" }`                                                           |
| `400` | Если вдруг матч по какой-то причине не добавится | `{ "detail": "Failed to record the match result." }`                                         |
| `400` | Если персонаж не состоит в паре матча            | `{ "detail": "The provided character IDs do not form a valid pair for the current round." }` |


## Затрагивает

- Модуль: [svc-battle](../services/svc-battle.md)

- Читает: [tbl-battles](../database/tbl-battles.md), [tbl-battle-pools](../database/tbl-battle-pools.md), [tbl-battle-matches](../database/tbl-battle-matches.md)

- Пишет: [tbl-battles](../database/tbl-battles.md), [tbl-battle-matches](../database/tbl-battle-matches.md), [tbl-characters](../database/tbl-characters.md)