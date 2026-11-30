# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/8

from itertools import combinations, permutations, product
from ...base import StrSplitSolution, answer
from typing import Dict, List, Tuple

class Solution(StrSplitSolution):
    _year = 2024
    _day = 8

    @answer(341)
    def part_1(self) -> int:
        items: Dict[str, List[Tuple[int, int]]] = dict()
        for y in range(len(self.input)):
            for x in range(len(self.input[y])):
                if self.input[y][x] != ".":
                    if self.input[y][x] not in items:
                        items[self.input[y][x]] = []
                    items[self.input[y][x]].append((x, y))
        antinodes = []
        for item in items:
            combs = list(combinations(items[item], 2))
            for comb in combs:
                dist = self.distance(comb[0], comb[1])
                antinodes.append((comb[0][0] + dist[0], comb[0][1] + dist[1]))
                antinodes.append((comb[1][0] - dist[0], comb[1][1] - dist[1]))
        antinodes = list(filter(lambda x: x[0] >= 0 and x[0] < len(self.input[0]) and x[1] >= 0 and x[1] < len(self.input), antinodes))
        return len(set(antinodes))

    # @answer(1234)
    def part_2(self) -> int:
        pass

    def distance(self, a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
        return ((a[0] - b[0]), (a[1] - b[1]))
    


    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
