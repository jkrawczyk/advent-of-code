# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/6

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2024
    _day = 6

    @answer(5534)
    def part_1(self) -> int:
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        obstacles = []
        visited = set()
        starting_position = (-1, -1)
        for y in range(len(self.input)):
            for x in range(len(self.input[y])):
                if self.input[y][x] == "#":
                    obstacles.append((x, y))
                if self.input[y][x] == "^":
                    starting_position = (x, y)
                    visited.add(starting_position)
        
        dir = 0
        while True:
            new_position = (starting_position[0] + dirs[dir][0], starting_position[1] + dirs[dir][1])
            if new_position in obstacles:
                dir = (dir + 1) % 4
            elif new_position[0] < 0 or new_position[0] >= len(self.input[0]) or new_position[1] < 0 or new_position[1] >= len(self.input):
                break
            else:
                starting_position = new_position
                visited.add(starting_position)

        return len(visited)


    # @answer(1234)
    def part_3(self) -> int:
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        obstacles = []
        visited = set()
        starting_position = (-1, -1)
        
        for y in range(len(self.input)):
            for x in range(len(self.input[y])):
                if self.input[y][x] == "#":
                    obstacles.append((x, y))
                if self.input[y][x] == "^":
                    starting_position = (x, y)
                    initial_position = (x, y)
                    # visited.add((starting_position[0], starting_position[1], dir))
        
        possible_xs = set([o[0] - 1 for o in obstacles if o[0] > 0] + ([o[0] + 1 for o in obstacles if o[0] + 1 < len(self.input[0])]))
        possible_ys = set([o[1] - 1 for o in obstacles if o[1] > 0] + ([o[1] + 1 for o in obstacles if o[1] + 1 < len(self.input)]))

        # print(possible_xs, possible_ys)

        sum = 0
        obstacles.append((-1, -1))

        for y in possible_ys:
            for x in possible_xs:
                starting_position = initial_position
                dir = 0
                visited = set(starting_position)

                if (x, y) == starting_position:
                    continue
                if (x, y) in obstacles:
                    continue

                # print(obstacles)
                obstacles[-1] = (x, y)
                # print((x, y))

                while True:
                    new_position = (starting_position[0] + dirs[dir][0], starting_position[1] + dirs[dir][1])
                    if new_position in obstacles:
                        dir = (dir + 1) % 4
                    elif (new_position[0], new_position[1], dir) in visited:
                        # print((x, y))
                        sum += 1
                        break
                    elif new_position[0] < 0 or new_position[0] >= len(self.input[0]) or new_position[1] < 0 or new_position[1] >= len(self.input):
                        break
                    else:
                        starting_position = new_position
                        visited.add((starting_position[0], starting_position[1], dir))
                
                # print(visited)   

        return sum

    # @answer(5534)
    def part_2(self) -> int:
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        obstacles = []
        visited = set()
        starting_position = (-1, -1)
        for y in range(len(self.input)):
            for x in range(len(self.input[y])):
                if self.input[y][x] == "#":
                    obstacles.append((x, y))
                if self.input[y][x] == "^":
                    starting_position = (x, y)
                    visited.add(starting_position)
        
        dir = 0
        i = 0
        sum = 0

        while True:
            obstacles.insert(i, (starting_position[0] + dirs[dir][0], starting_position[1] + dirs[dir][1]))
            if self.is_loop(obstacles, starting_position, dirs, dir, visited):
                sum += 1
                break
            obstacles.pop(i)
            starting_position = (starting_position[0] + dirs[dir][0], starting_position[1] + dirs[dir][1])
            dir = (dir + 1) % 4
            i += 1

        return len(visited)
    
    def is_loop(self, obstacles, starting_position, dirs, dir, visited):
        start = starting_position
        obs = obstacles.copy()
        cur_dir = dir
        cur_visited = visited.copy()
        while True:
            new_position = (start[0] + dirs[cur_dir][0], start[1] + dirs[cur_dir][1])
            # print(new_position)
            if new_position in obs:
                cur_dir = (cur_dir + 1) % 4
            elif new_position[0] < 0 or new_position[0] >= len(self.input[0]) or new_position[1] < 0 or new_position[1] >= len(self.input):
                return False 
            elif (new_position[0], new_position[1], cur_dir) in cur_visited:
                return True
            else:
                start = new_position
                cur_visited.add(start)

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
