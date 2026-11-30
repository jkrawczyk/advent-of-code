# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/5

from ...base import StrSplitSolution, answer
import math


class Solution(StrSplitSolution):
    _year = 2024
    _day = 5

    @answer(6951)
    def part_1(self) -> int:
        rulesMap = {}
        rules = True
        sum = 0
        for line in self.input:
            should_continue = False
            if rules:
                if line == "":
                    rules = False
                    continue
                x, y = line.split("|")
                if x not in rulesMap:
                    rulesMap[x] = set()
                rulesMap[x].add(y)
            else:
                visited = []
                for x in line.split(","):
                    if x in rulesMap:
                        if rulesMap[x] & set(visited):
                            should_continue = True
                    visited.append(x)
                if should_continue:
                    continue
                sum += int(visited[math.floor(len(visited) / 2)])
        return sum


    # @answer(1234)
    def part_2(self) -> int:
        rulesMap = {}
        rules = True
        sum = 0
        incorrect = []
        for line in self.input:
            should_continue = False
            if rules:
                if line == "":
                    rules = False
                    continue
                x, y = line.split("|")
                if x not in rulesMap:
                    rulesMap[x] = set()
                rulesMap[x].add(y)
            else:
                visited = []
                fixed = False 
                for x in line.split(","):    
                    if x in rulesMap:
                        common = rulesMap[x] & set(visited)
                        if len(common) > 0:
                            print(x, common)
                            incorrect_value = common.pop()
                            index = visited.index(incorrect_value)
                            visited[index] = x
                            visited.append(incorrect_value)
                            fixed = True
                        else:
                            visited.append(x)
                if fixed:
                    print(visited)
                    incorrect.append(visited)
                    sum += int(visited[math.floor(len(visited) / 2)])
                
        return sum

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
