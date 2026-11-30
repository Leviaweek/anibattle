import os
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated, TypedDict, cast

from fastapi import Depends, FastAPI, Request
from numpy.random import Generator, default_rng
from psycopg import AsyncConnection
from psycopg.conninfo import make_conninfo
from psycopg.rows import TupleRow
from psycopg_pool import AsyncConnectionPool

from anibattle.db.repository import AsyncBattleRepository

type Pool = AsyncConnectionPool[AsyncConnection[TupleRow]]


class AppState(TypedDict):
    pool: Pool
    generator: Generator


def get_conninfo() -> str:
    return make_conninfo(
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
    )


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[AppState]:
    connection_url = get_conninfo()
    generator = default_rng()

    async with AsyncConnectionPool(connection_url, connection_class=AsyncConnection, open=False) as pool:
        await pool.wait()

        yield {"pool": pool, "generator": generator}


def get_state(request: Request) -> AppState:
    return cast("Request[AppState]", request).state


def get_pool(request: Request) -> Pool:
    state = get_state(request)
    return state["pool"]


async def get_connection(pool: Annotated[Pool, Depends(get_pool)]) -> AsyncIterator[AsyncConnection]:
    async with pool.connection() as connection:
        yield connection


def get_battle_repository(
    connection: Annotated[AsyncConnection, Depends(get_connection)],
) -> AsyncBattleRepository:
    return AsyncBattleRepository(connection)


def get_generator(request: Request) -> Generator:
    state = get_state(request)
    return state["generator"]


AsyncBattleRepositoryDep = Annotated[AsyncBattleRepository, Depends(get_battle_repository)]

GeneratorDep = Annotated[Generator, Depends(get_generator)]
