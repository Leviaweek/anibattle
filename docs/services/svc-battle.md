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
| Метод                  | Контракт                          | Описание |
| ---------------------- | --------------------------------- | -------- |
| `GET /api/battle/{id}` | [get-battle](../api/get-battle)   |          |
| `POST /api/battle`     | [post-battle](../api/post-battle) |          |

## Данные 
- Владеет (единственный пишет): [[tbl-]] 
- Читает: [[tbl-]]