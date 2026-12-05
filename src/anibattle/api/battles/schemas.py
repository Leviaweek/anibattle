from datetime import datetime
from uuid import UUID

from anibattle.schemas.dtos import CharacterRatingDto, Dto, PoolCharacterDto

BATTLE_NOT_FOUND_DETAIL = "Battle not found"


class GetBattleResponse(Dto, frozen=True):
    battle_id: UUID
    round_count: int
    resolved_at: datetime | None = None
    characters_pool: list[PoolCharacterDto]


class BattleNotFoundResponse(Dto, frozen=True):
    detail: str = BATTLE_NOT_FOUND_DETAIL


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


class MakeChoiceRequest(Dto, frozen=True):
    winner_id: UUID


INCORRECT_PAIR_DETAIL = "The provided character IDs do not form a valid pair for the current round."


class IncorrectPairResponse(Dto, frozen=True):
    detail: str = INCORRECT_PAIR_DETAIL


BATTLE_ALREADY_RESOLVED_DETAIL = "The battle has already been resolved."


class BattleAlreadyResolvedResponse(Dto, frozen=True):
    detail: str = BATTLE_ALREADY_RESOLVED_DETAIL


class GetBattleRatingResponse(Dto, frozen=True):
    ratings: list[CharacterRatingDto]


BATTLE_NOT_RESOLVED_DETAIL = "The battle is not finished yet."


class BattleNotResolvedResponse(Dto, frozen=True):
    detail: str = BATTLE_NOT_RESOLVED_DETAIL
