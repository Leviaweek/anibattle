import asyncio
import os

from numpy import random
from psycopg.conninfo import make_conninfo
from psycopg_pool import AsyncConnectionPool

from anibattle.db.repository import AsyncBattleRepository
from anibattle.services.battle_service import BattleContext, get_next_pair


async def main():
    conninfo = make_conninfo(
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
    )

    async with (
        AsyncConnectionPool(conninfo, open=False) as pool,
        pool.connection() as conn,
    ):
        repository = AsyncBattleRepository(conn)

        MATCH_COUNT = 32
        round_count = BattleContext.calculate_round_count(MATCH_COUNT)
        (battle, _) = await repository.create_battle_with_pool(MATCH_COUNT, round_count)
        SEED = 42
        rng = random.default_rng(SEED)

        for _ in range(32):
            details = await repository.get_battle_details(battle.id)

            if details is None:
                raise RuntimeError("Battle not found")

            context = BattleContext.from_details(details)

            pair = get_next_pair(context, rng)
            print(f"Next pair: {pair[0].name} vs {pair[1].name}")
            state = context.calculate_state()
            print(state)
            user_input = int(input("Enter the winner (1 or 2): "))
            choice = user_input - 1
            _ = await repository.add_battle_match(
                context.battle_id,
                context.current_round,
                pair[choice].id,
                pair[1 - choice].id,
            )

        details = await repository.get_battle_details(battle.id)

        if details is None:
            raise RuntimeError("Battle not found")

        context = BattleContext.from_details(details)

        state = context.calculate_final_state()
        print(state)


if __name__ == "__main__":
    asyncio.run(main())
