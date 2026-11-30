from datetime import datetime
from uuid import UUID

from anibattle.schemas.dtos import Dto, PoolCharacterDto


class GetBattleResponse(Dto, frozen=True):
    battle_id: UUID
    round_count: int
    resolved_at: datetime | None = None
    characters_pool: list[PoolCharacterDto]


class BattleNotFoundResponse(Dto, frozen=True):
    detail: str = "Battle not found"


class CreateBattlRequest(Dto, frozen=True):
    pool_size: int


class CreateBattleResponse(Dto, frozen=True):
    battle_id: UUID
    round_count: int
    resolved_at: datetime | None = None
    characters_pool: list[PoolCharacterDto]


class GetPairResponse(Dto, frozen=True):
    character1_id: UUID
    character2_id: UUID
