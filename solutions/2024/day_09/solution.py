# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/9

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2024
    _day = 9

    # @answer(1234)
    def part_1(self) -> int:
        values = []
        for i in range(0, len(self.input[0]), 2):
            values += [int(i / 2)] * int(self.input[0][i])
            if i + 1 < len(self.input[0]):
                values += [-1] * int(self.input[0][i + 1])

        i = 0
        while True:
            last_digit = self.find_last_digit(values)
            if last_digit < i:
                break
            if values[i] == -1:
                values = values[:i] + [values[last_digit]] + values[i + 1:last_digit] + values[last_digit + 1:]
            i += 1
            if i == len(values):
                break

        print(values)

        sum = 0
        for i in range(len(values)):
            if values[i] == -1:
                return sum
            sum += i * int(values[i])

        return sum

    def find_last_digit(self, str):
        for i in range(len(str) - 1, -1, -1):
            if str[i] >= 0:
                return i     

    # @answer(1234)
    def part_2(self) -> int:
        pass

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
