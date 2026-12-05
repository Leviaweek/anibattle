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
| Метод                          | Контракт                          | Описание                            |
| ------------------------------ | --------------------------------- | ----------------------------------- |
| `GET /api/battle/{id}`         | [get-battle](../api/get-battle)   | Получение батла по айди             |
| `POST /api/battle`             | [post-battle](../api/post-battle) | Создание нового батла с пулом       |
| `GET /api/battle/{id}/pair`    | [[get-pair]]                      | Получение следующей пары персонажей |
| `POST /api/battle/{id}/choice` | [[make-choice]]                   | Сделать выбор из двух персонажей    |
| `GET /api/battle/{id}/rating`  | [[get-rating]]                    | Получение рейтинга батла            |

## Данные 
- Владеет (единственный пишет): [[tbl-battles]], [[tbl-battle-pools]], [[tbl-battle-matches]] 
- Читает: [[tbl-characters]]