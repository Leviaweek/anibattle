---
type: service
project: anibattle
status: draft
created: 2026-11-18
tags:
  - service
---

# svc-battle

## Назначение
**Доменная логика, чтение/публикация баттлов и их результатов**


## Делает
- RW баттл и их результатов в репозиторий
- Вычисляет доменную логику


## Не делает
- Добавления персонажей, аниме


## Основная реализация
- Роутер и схемы API: [`src/anibattle/api/battles/`](../../src/anibattle/api/battles/router.py)
- Доменная логика: [`src/anibattle/services/battle_service.py`](../../src/anibattle/services/battle_service.py)
- Репозиторий БД: [`src/anibattle/db/repository.py`](../../src/anibattle/db/repository.py) (`AsyncBattleRepository`)


## API 
| Метод                          | Контракт                             | Описание                            |
| ------------------------------ | ------------------------------------ | ----------------------------------- |
| `GET /api/battle/{id}`         | [get-battle](../api/get-battle.md)   | Получение батла по айди             |
| `POST /api/battle`             | [post-battle](../api/post-battle.md) | Создание нового батла с пулом       |
| `GET /api/battle/{id}/pair`    | [get-pair](../api/get-pair.md)       | Получение следующей пары персонажей |
| `POST /api/battle/{id}/choice` | [make-choice](../api/make-choice.md) | Сделать выбор из двух персонажей    |
| `GET /api/battle/{id}/rating`  | [get-rating](../api/get-rating.md)   | Получение рейтинга батла            |

## Данные 
- Владеет (единственный пишет): [tbl-battles](../database/tbl-battles.md), [tbl-battle-pools](../database/tbl-battle-pools.md), [tbl-battle-matches](../database/tbl-battle-matches.md) 
- Читает: [tbl-characters](../database/tbl-characters.md)