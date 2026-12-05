---
type: data-model
project: anibattle
status: draft
created: 2026-11-18
tags:
  - database
---

# Модель данных — anibattle

```mermaid
erDiagram
    Anime ||--o{ Characters : "has (AnimeId)"
    Characters ||--o{ CharacterCards : "has (CharacterId)"
    Cards ||--o{ CharacterCards : "linked to (CardId)"

    Battles ||--o{ BattlePools : "contains (BattleId)"
    Characters ||--o{ BattlePools : "in pool (CharacterId)"

    Battles ||--o{ BattleMatches : "has rounds (BattleId)"
    Characters ||--o{ BattleMatches : "wins (WinnerId)"
    Characters ||--o{ BattleMatches : "loses (LoserId)"

    Anime {
        uuid Id PK
        text Name UK
    }
    Characters {
        uuid Id PK
        text Name
        double_precision Elo "default 1500.0"
        int BattleCount "default 0"
        uuid AnimeId FK
    }
    Cards {
        uuid Id PK
        text ObjectKey UK
        timestamptz CreatedAt
    }
    CharacterCards {
        uuid Id PK
        uuid CardId FK
        uuid CharacterId FK
    }
    Battles {
        uuid Id PK
        timestamptz CreatedAt
        timestamptz ResolvedAt "nullable"
        int RoundCount "default 0"
    }
    BattlePools {
        uuid Id PK
        uuid BattleId FK "ix_BattlePools_BattleId"
        uuid CharacterId FK
        double_precision CachedElo "default 1000.0"
    }
    BattleMatches {
        uuid Id PK
        uuid BattleId FK "ix_BattleMatches_BattleId"
        int Round
        uuid WinnerId FK
        uuid LoserId FK
        timestamptz CreatedAt
    }
```

## Таблицы
- [tbl-anime](tbl-anime.md) — аниме-тайтлы
- [tbl-characters](tbl-characters.md) — персонажи и их глобальный Elo
- [tbl-cards](tbl-cards.md) — изображения/карточки в object storage
- [tbl-character-cards](tbl-character-cards.md) — связь персонажей и карточек
- [tbl-battles](tbl-battles.md) — баттлы
- [tbl-battle-pools](tbl-battle-pools.md) — пул персонажей конкретного баттла (с `CachedElo`)
- [tbl-battle-matches](tbl-battle-matches.md) — история матчей (раундов) внутри баттла
