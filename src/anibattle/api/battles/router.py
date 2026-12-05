from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from anibattle.api.battles.schemas import (
    BATTLE_ALREADY_RESOLVED_DETAIL,
    BATTLE_NOT_FOUND_DETAIL,
    BATTLE_NOT_RESOLVED_DETAIL,
    INCORRECT_PAIR_DETAIL,
    BattleAlreadyResolvedResponse,
    BattleNotFoundResponse,
    BattleNotResolvedResponse,
    CreateBattleResponse,
    CreateBattlRequest,
    GetBattleRatingResponse,
    GetBattleResponse,
    GetPairResponse,
    IncorrectPairResponse,
    MakeChoiceRequest,
)
from anibattle.api.dependencies import AsyncBattleRepositoryDep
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
    responses={404: {"model": BattleNotFoundResponse}, 400: {"model": BattleAlreadyResolvedResponse}},
    summary="Get next pair of characters for a battle",
    description="Returns the next pair of characters to be matched in a specific battle.",
)
async def get_pair(id: UUID, repository: AsyncBattleRepositoryDep) -> GetPairResponse:
    details = await repository.get_battle_details(id)

    if details is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BATTLE_NOT_FOUND_DETAIL)

    context = BattleContext.from_details(details)

    if (details.battle.resolved_at is not None) or context.is_finished:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=BATTLE_ALREADY_RESOLVED_DETAIL)

    (character1, character2) = get_next_pair(context)

    return GetPairResponse(character1_id=character1.id, character2_id=character2.id)


@router.post(
    "/{id}/choice",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"model": BattleNotFoundResponse}, 400: {"model": IncorrectPairResponse | BattleAlreadyResolvedResponse}},
    summary="Make a choice for a battle",
    description="Records the choice of a winner between two characters in a specific battle.",
)
async def make_choice(id: UUID, request: MakeChoiceRequest, repository: AsyncBattleRepositoryDep):

    async with repository.transaction():
        details = await repository.get_battle_details(id, for_update=True)

        if details is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BATTLE_NOT_FOUND_DETAIL)

        context = BattleContext.from_details(details)

        if (details.battle.resolved_at is not None) or context.is_finished:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=BATTLE_ALREADY_RESOLVED_DETAIL)

        pair = get_next_pair(context)

        if request.winner_id not in (pair[0].id, pair[1].id):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=INCORRECT_PAIR_DETAIL)

        last_match = await repository.add_battle_match(
            id, context.current_round, request.winner_id, pair[0].id if request.winner_id == pair[1].id else pair[1].id
        )

        if last_match is None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to record the match result.")

        context.battles.append(last_match)

        if context.is_finished:
            global_delta = context.calculate_global_delta()
            await repository.resolve_battle(id, global_delta)


@router.get(
    "/{id}/rating",
    status_code=status.HTTP_200_OK,
    responses={404: {"model": BattleNotFoundResponse}, 400: {"model": BattleNotResolvedResponse}},
    response_model=GetBattleRatingResponse,
    summary="Get battle rating",
    description="Returns the rating of characters in a specific battle after it has been resolved.",
)
async def get_rating(id: UUID, repository: AsyncBattleRepositoryDep):
    details = await repository.get_battle_details(id)

    if details is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=BATTLE_NOT_FOUND_DETAIL)

    context = BattleContext.from_details(details)

    if not context.is_finished:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=BATTLE_NOT_RESOLVED_DETAIL)

    rating = context.calculate_ranking()

    return rating
