# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/12

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2024
    _day = 12

    @answer(1464678)
    def part_1(self) -> int:
        visited = set()
        sum = 0

        for i in range(len(self.input)):
            for j in range(len(self.input[0])):
                if (i, j) not in visited:
                    letter = self.input[i][j]
                    area, perimeter = self.flood_fill(self.input, i, j, visited, letter)
                    sum += area * perimeter
        return sum

    # @answer(1234)
    def part_2(self) -> int:
        visited = set()
        sum = 0

        for j in range(len(self.input)):
            for i in range(len(self.input[0])):
                if (i, j) not in visited:
                    letter = self.input[j][i]
                    area, perimeter = self.flood_fill_2(self.input, i, j, visited, letter)
                    print(letter, area, perimeter)
                    sum += area * perimeter
        return sum

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass

    def flood_fill(self, grid, x, y, visited, letter):
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        stack = [(x, y)]
        area = 0
        perimeter = 0

        while stack:
            cx, cy = stack.pop()
            if (cx, cy) in visited:
                continue
            visited.add((cx, cy))
            area += 1

            # Check neighbors
            for dx, dy in dirs:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                    if grid[nx][ny] == letter:
                        stack.append((nx, ny))
                    else:
                        perimeter += 1  # Edge contributes to perimeter
                else:
                    perimeter += 1  # Edge contributes to perimeter (out of bounds)

        return area, perimeter

    def flood_fill_2(self, grid, x, y, visited, letter):
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        stack = [(x, y)]
        area = 0
        perimeter = 0

        while stack:
            cx, cy = stack.pop(0)
            if (cx, cy) in visited:
                continue
            print("pop -> ", (cx, cy))
            visited.add((cx, cy))
            area += 1

            # Check neighbors
            first = False
            dir = 0
            
            for i in range(4):
                dx, dy = dirs[i]
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid):
                    if grid[ny][nx] == letter:
                        if not first and i != dir:
                            # print("next -> ", (nx, ny))
                            dir = i
                            first = True
                            stack = [(nx, ny)] + stack
                            perimeter += 1
                    elif i != dir:
                        perimeter += 1
                else:
                    perimeter += 1
        return area, perimeter

    def find_areas(self, grid):
        visited = set()
        areas = []

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if (i, j) not in visited:
                    letter = grid[i][j]
                    area, perimeter = self.flood_fill(grid, i, j, visited, letter)
                    areas.append((letter, area, perimeter))

        return areas
