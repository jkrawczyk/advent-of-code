# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/7

from ...base import StrSplitSolution, answer
from itertools import product


class Solution(StrSplitSolution):
    _year = 2024
    _day = 7

    # @answer(1234)
    def part_1(self) -> int:
        operations = {
            '+': lambda x, y: x + y,
            '*': lambda x, y: x * y
        }
        ops = ['+', '*']
        sum_all = 0
        for line in self.input:
            # print(line)
            value = int(line.split(":")[0])
            numbers = [int(x) for x in line.split(":")[1].strip().split()]
            # print(numbers)
            all_combinations = list(product(ops, repeat=len(numbers) - 1))
            # print(all_combinations)
            for combination in all_combinations:
                sum = numbers[0]
                for i in range(len(numbers) - 1):
                    sum = operations[combination[i]](sum, numbers[i + 1])
                # print(combination, sum)
                if sum == value:
                    print(value, combination)
                    sum_all += value
                    break
        return sum_all

    # @answer(1234)
    def part_2(self) -> int:
        pass

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
