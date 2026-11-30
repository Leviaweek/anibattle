from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from anibattle.api.battles.schemas import BattleNotFoundResponse, CreateBattleResponse, CreateBattlRequest, GetBattleResponse, GetPairResponse
from anibattle.api.dependencies import AsyncBattleRepositoryDep, GeneratorDep
from anibattle.db.entities import DbBattle
from anibattle.services.battle_service import BattleContext, get_next_pair

router = APIRouter(prefix="/api/battle")


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
    response_model=GetBattleResponse,
    responses={404: {"model": BattleNotFoundResponse}},
    summary="Get battle details",
    description="Returns the details of a specific battle, including its ID, round count, resolved status, "
    + "and the pool of characters involved in the battle.",
)
async def get_battle(id: UUID, repository: AsyncBattleRepositoryDep) -> GetBattleResponse:
    battle: DbBattle | None = await repository.get_battle(id)
    if battle is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Battle not found")

    pool = await repository.get_characters_pool(id)
    dtos_pool = [character.to_dto() for character in pool]

    return GetBattleResponse(
        battle_id=battle.id,
        round_count=battle.round_count,
        resolved_at=battle.resolved_at,
        characters_pool=dtos_pool,
    )


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=CreateBattleResponse,
    summary="Create a new battle",
    description="Creates a new battle with the specified parameters.",
)
async def post_battle(request: CreateBattlRequest, repository: AsyncBattleRepositoryDep):
    pool_size = request.pool_size

    if pool_size < 2 or pool_size % 2 != 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The number of characters must be even and at least 2.",
        )

    round_count = BattleContext.calculate_round_count(pool_size)

    (battle, pool) = await repository.create_battle_with_pool(pool_size, round_count)

    dtos_pool = [character.to_dto() for character in pool]

    return GetBattleResponse(
        battle_id=battle.id,
        round_count=battle.round_count,
        resolved_at=battle.resolved_at,
        characters_pool=dtos_pool,
    )


@router.get(
    "/{id}/pair",
    status_code=status.HTTP_200_OK,
    response_model=GetPairResponse,
    responses={404: {"model": BattleNotFoundResponse}},
    summary="Get next pair of characters for a battle",
    description="Returns the next pair of characters to be matched in a specific battle.",
)
async def get_pair(id: UUID, generator: GeneratorDep, repository: AsyncBattleRepositoryDep) -> GetPairResponse:
    details = await repository.get_battle_details(id)

    if details is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Battle not found")

    context = BattleContext.from_details(details)

    (character1, character2) = get_next_pair(context, generator)

    return GetPairResponse(character1_id=character1.id, character2_id=character2.id)


async def make_choice(id: UUID):
    pass
