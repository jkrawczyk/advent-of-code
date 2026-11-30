# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/10

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2024
    _day = 10

    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    @answer(557)
    def part_1(self) -> int:
        sum = 0
        for j in range(len(self.input)):
            for i in range(len(self.input[0])):
                if self.input[j][i] == '0':
                    new_var = self.move(0, i, j)
                    sum += len(new_var)

        return sum


    def move(self, h, x, y):
        heads = set()
        
        if h == 9:
            heads.add((x, y))

        for dir in self.dirs:
            new_x, new_y = x + dir[0], y + dir[1]

            if new_x < 0 or new_y < 0 or new_x >= len(self.input[0]) or new_y >= len(self.input):
                continue
            elif int(self.input[new_y][new_x]) == h + 1:
                heads.update(self.move(h + 1, new_x, new_y))

        return heads
    
    @answer(1062)
    def part_2(self) -> int:
        paths = set()
        sum = 0
        for j in range(len(self.input)):
            for i in range(len(self.input[0])):
                if self.input[j][i] == '0':
                    new_var = self.move2(0, i, j, [])
                    paths.update(new_var)
                    sum += len(new_var)
        return sum

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass

    def move2(self, h, x, y, path: list[tuple[int, int]]):
        all_paths = set()
        
        if h == 9:
            all_paths.add(tuple(path))

        for dir in self.dirs:
            new_x, new_y = x + dir[0], y + dir[1]

            if new_x < 0 or new_y < 0 or new_x >= len(self.input[0]) or new_y >= len(self.input):
                continue
            elif int(self.input[new_y][new_x]) == h + 1:
                path.append((new_x, new_y))
                all_paths.update(self.move2(h + 1, new_x, new_y, path))

        return all_paths
