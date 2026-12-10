import hashlib
from dataclasses import dataclass
from math import ceil, log2
from typing import final, override
from uuid import UUID

from anibattle.api.battles.schemas import CharacterRatingDto
from anibattle.db.entities import (
    DbBattleDetails,
    DbBattleMatch,
    DbPoolCharacter,
)
from anibattle.schemas.calculations import (
    buchholz,
    sonneborn_berger,
    tiebreak,
    update_elo,
)


@final
class BattleContext:
    K = 20

    def __init__(
        self,
        id: UUID,
        characters_pool: list[DbPoolCharacter],
        battles: list[DbBattleMatch],
        round_count: int,
    ):
        self.characters_pool: list[DbPoolCharacter] = characters_pool
        self.battles: list[DbBattleMatch] = battles
        self.round_count: int = round_count
        self.battle_id: UUID = id

    @property
    def current_match_index(self) -> int:
        return len(self.battles) % (len(self.characters_pool) // 2)

    @staticmethod
    def from_details(details: DbBattleDetails) -> BattleContext:
        return BattleContext(
            id=details.battle.id,
            characters_pool=details.pool,
            battles=details.matches,
            round_count=details.battle.round_count,
        )

    @property
    def total_matches(self) -> int:
        return self.round_count * (len(self.characters_pool) // 2)

    @property
    def is_finished(self) -> bool:
        return len(self.battles) >= self.total_matches

    @property
    def current_round(self) -> int:
        return len(self.battles) // (len(self.characters_pool) // 2)

    @staticmethod
    def calculate_round_count(pool_size: int) -> int:
        if pool_size < 2 or pool_size % 2 != 0:
            raise ValueError("The number of characters must be even and at least 2.")
        return ceil(log2(pool_size))

    def calculate_elo(self) -> dict[UUID, float]:
        elo = {c.id: 1000.0 for c in self.characters_pool}
        for match in self.battles:
            elo[match.winner_id], elo[match.loser_id] = update_elo(
                elo[match.winner_id],
                elo[match.loser_id],
                1.0,
                k_factor=self.K,
            )
        return elo

    def calculate_played(self) -> dict[UUID, int]:
        played = {c.id: 0 for c in self.characters_pool}
        for match in self.battles:
            played[match.winner_id] += 1
            played[match.loser_id] += 1
        return played

    def calculate_opponents(self) -> dict[UUID, set[UUID]]:
        opponents: dict[UUID, set[UUID]] = {c.id: set() for c in self.characters_pool}
        for match in self.battles:
            opponents[match.winner_id].add(match.loser_id)
            opponents[match.loser_id].add(match.winner_id)
        return opponents

    def calculate_defeated(self) -> dict[UUID, set[UUID]]:
        defeated: dict[UUID, set[UUID]] = {c.id: set() for c in self.characters_pool}
        for match in self.battles:
            defeated[match.winner_id].add(match.loser_id)
        return defeated

    def calculate_candidates(self, played: dict[UUID, int] | None = None) -> list[DbPoolCharacter]:
        if played is None:
            played = self.calculate_played()
        return [c for c in self.characters_pool if played[c.id] == self.current_round]

    def calculate_global_delta(self) -> dict[UUID, float]:
        if not self.is_finished:
            raise ValueError("Battle is not finished.")

        start_elo = {c.id: c.cached_elo for c in self.characters_pool}
        deltas = {c.id: 0.0 for c in self.characters_pool}
        for match in self.battles:
            winner_elo, loser_elo = start_elo[match.winner_id], start_elo[match.loser_id]
            winner_new_elo, loser_new_elo = update_elo(winner_elo, loser_elo, 1.0, k_factor=self.K)
            deltas[match.winner_id] += winner_new_elo - winner_elo
            deltas[match.loser_id] += loser_new_elo - loser_elo
        return deltas

    def calculate_state(self) -> BattleState:
        played = self.calculate_played()
        return BattleState(
            names={c.id: c.name for c in self.characters_pool},
            elo=self.calculate_elo(),
            played=played,
            opponents=self.calculate_opponents(),
            candidates=self.calculate_candidates(played),
            defeated=self.calculate_defeated(),
        )

    def calculate_ranking(self) -> list[CharacterRatingDto]:
        if not self.is_finished:
            raise ValueError("Battle is not finished.")

        elo = self.calculate_elo()
        played = self.calculate_played()
        opponents = self.calculate_opponents()
        defeated = self.calculate_defeated()
        global_delta = self.calculate_global_delta()

        buchholz_scores = {c.id: buchholz(elo, opponents, c.id) for c in self.characters_pool}
        sb_scores = {c.id: sonneborn_berger(elo, defeated, c.id) for c in self.characters_pool}

        ranked = sorted(
            self.characters_pool,
            key=lambda c: (
                -round(elo[c.id], 6),
                -round(buchholz_scores[c.id], 6),
                -round(sb_scores[c.id], 6),
                tiebreak(self.battle_id, c.id),
            ),
        )

        return [
            CharacterRatingDto(
                character_id=c.id,
                name=c.name,
                local_elo=round(elo[c.id], 2),
                global_delta=round(global_delta[c.id], 2),
                wins=len(defeated[c.id]),
                losses=played[c.id] - len(defeated[c.id]),
                buchholz=round(buchholz_scores[c.id], 2),
                sonneborn_berger=round(sb_scores[c.id], 2),
            )
            for c in ranked
        ]


@dataclass
class BattleState:
    names: dict[UUID, str]
    elo: dict[UUID, float]
    played: dict[UUID, int]
    opponents: dict[UUID, set[UUID]]
    candidates: list[DbPoolCharacter]
    defeated: dict[UUID, set[UUID]]

    @override
    def __str__(self) -> str:
        candidate_ids = {c.id for c in self.candidates}
        width: int = max(4, *(len(n) for n in self.names.values()))

        lines = [f"  {'Name':<{width}}  {'Elo':>7}  {'Played':>6}  Opponents"]
        for char_id in sorted(self.names, key=lambda i: -self.elo[i]):
            mark = "*" if char_id in candidate_ids else " "
            opponents = ", ".join(sorted(self.names[o] for o in self.opponents[char_id]))
            lines.append(f"{mark} {self.names[char_id]:<{width}}  {self.elo[char_id]:>7.1f}  {self.played[char_id]:>6}  {opponents or '-'}")
        lines.append("* - has not played in the current round yet")
        return "\n".join(lines)


def get_next_pair(battle_context: BattleContext) -> tuple[DbPoolCharacter, DbPoolCharacter]:
    if battle_context.is_finished:
        raise ValueError("Battle is already finished.")

    elo = battle_context.calculate_elo()
    opponents = battle_context.calculate_opponents()
    candidates = battle_context.calculate_candidates()

    first = max(candidates, key=lambda c: (elo[c.id], pair_tiebreak(battle_context.battle_id, battle_context.current_round, 1, c.id)))
    candidates.remove(first)

    pool = [c for c in candidates if c.id not in opponents[first.id]] or candidates

    second = min(
        pool,
        key=lambda c: (abs(elo[c.id] - elo[first.id]), pair_tiebreak(battle_context.battle_id, battle_context.current_round, 2, c.id)),
    )
    return first, second


def pair_tiebreak(battle_id: UUID, match_index: int, slot: int, character_id: UUID) -> bytes:
    return hashlib.sha256(f"{battle_id}:{match_index}:{slot}:{character_id}".encode()).digest()


def print_ratings(state: BattleState, characters: list[DbPoolCharacter], battle_id: UUID) -> None:
    ranking = sorted(
        characters,
        key=lambda c: (
            -round(state.elo[c.id], 6),
            -round(buchholz(state.elo, state.opponents, c.id), 6),
            -round(sonneborn_berger(state.elo, state.defeated, c.id), 6),
            tiebreak(battle_id, c.id),
        ),
    )
    for place, c in enumerate(ranking, start=1):
        elo = round(state.elo[c.id], 2)
        stats = (
            f"Elo: {elo}, Buchholz: {buchholz(state.elo, state.opponents, c.id)}, "
            + f"Sonneborn-Berger: {sonneborn_berger(state.elo, state.defeated, c.id)}"
        )
        print(f"{place}. {c.name} ({stats})")
