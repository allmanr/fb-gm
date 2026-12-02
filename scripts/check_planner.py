#!/usr/bin/env python3
"""Offline exhaustive checks on tiny fixed-player pools, not a full adaptive-week oracle."""
import functools
import itertools
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gm


def best_fixed_pools(slots, players, days):
    """Each (id, positions, FP/g, {day: play chance}) belongs to one slot for all its games.

    A slot chooses one player per day before seeing that day's score. No player can feed two slots.
    This is exhaustive only within that restricted policy family. Intended for small offline fixtures.
    """
    options = [[j for j, slot in enumerate(slots) if gm.draft.SLOT_ELIGIBLE[slot] & set(pos)]
               for _, pos, _, _ in players]
    if any(not choices for choices in options):
        raise ValueError('Every fixture player needs an eligible slot')
    if len(players) > 10 or len(slots) > 4 or gm.math.prod(map(len, options)) > 100000:
        raise ValueError('Fixture exceeds the bounded exhaustive check')

    @functools.lru_cache(None)
    def value(group):
        return gm.stop_value([[(players[i][2], players[i][3][day]) for i in group
                               if players[i][3].get(day, 0) > 0] for day in days])

    best, groups = -float('inf'), ()
    for assignment in itertools.product(*options):
        candidate = tuple(tuple(i for i, j in enumerate(assignment) if j == slot) for slot in range(len(slots)))
        total = sum(value(group) for group in candidate)
        if total > best:
            best, groups = total, candidate
    return best, groups


def check():
    # A single game cannot fill two slots. Two independent games can fill both.
    one = [('a', ['SF'], 40, {0: 1})]
    assert round(best_fixed_pools(['F', 'UTIL'], one, [0])[0], 1) == 40.0
    assert round(best_fixed_pools(['F', 'UTIL'], one + [('b', ['PG'], 40, {0: 1})], [0])[0], 1) == 80.0
    # A flexible big must leave F available for a forward who cannot play C.
    players = [('a', ['SF'], 9, {1: 1}), ('b', ['C'], 10, {1: 1}),
               ('flex', ['PF', 'C'], 50, {0: 1}), ('forward', ['SF'], 49, {0: 1})]
    slots, days = ['F', 'C'], [0, 1]
    games = {p: dates for p, _, _, dates in players}
    rates = {p: rate for p, _, rate, _ in players}
    pos = {p: positions for p, positions, _, _ in players}
    base = {0: 'a', 1: 'b'}
    plan = gm.rotation(slots, base, ['flex', 'forward'], games, days, pos, rates)
    actual = sum(gm.stop_value(gm.slot_days(days, base[i], {day: plan[day][i] for day in days if i in plan[day]},
                                           games, rates)) for i in range(2))
    optimum, _ = best_fixed_pools(slots, players, days)
    assert plan[0] == {0: 'forward', 1: 'flex'}, plan
    assert abs(actual - optimum) < .01, (actual, optimum)
    print('ok: bounded planner oracle, no duplicate games, flexible-player allocation')


if __name__ == '__main__':
    check()
