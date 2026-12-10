from datetime import datetime
from typing import ClassVar
from uuid import UUID

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class Dto(BaseModel, frozen=True):
    model_config: ClassVar[ConfigDict] = ConfigDict(alias_generator=to_camel, populate_by_name=True)


class CharacterDto(Dto, frozen=True):
    id: UUID
    name: str
    elo: float
    battle_count: int


class CardDto(Dto, frozen=True):
    id: UUID
    object_key: str


class BattleDto(Dto, frozen=True):
    id: UUID
    round_count: int
    resolved_at: datetime | None


class BattleMatchDto(Dto, frozen=True):
    id: UUID
    battle_id: UUID
    round: int
    winner_id: UUID
    loser_id: UUID
    created_at: datetime


class AnimeDto(Dto, frozen=True):
    id: UUID
    name: str


class PoolCharacterDto(Dto, frozen=True):
    id: UUID
    name: str
    cached_elo: float
    anime_id: UUID


class CharacterRatingDto(Dto, frozen=True):
    character_id: UUID
    name: str
    local_elo: float
    global_delta: float
    wins: int
    losses: int
    buchholz: float
    sonneborn_berger: float
