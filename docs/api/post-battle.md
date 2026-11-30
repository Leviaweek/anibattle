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

```json
{
	poolSize: int
}
```


## Responses

| Код   | Когда   | Тело                                                                                  |
| ----- | ------- | ------------------------------------------------------------------------------------- |
| `201` | Успешно | `{ battle_id: uuid, round_count: int, resolved_at datetime \| none, character_pool }` |
| `400` |         | `{ "detail": str }`                                                                   |


## Затрагивает

- Модуль: [[svc-battle]]

- Пишет: [[tbl-battles]], [[tbl-battle-pools]]