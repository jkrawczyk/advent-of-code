# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/11

from ...base import StrSplitSolution, answer

from concurrent.futures import ThreadPoolExecutor


class Solution(StrSplitSolution):
    _year = 2024
    _day = 11

    @answer(235850)
    def part_1(self) -> int:
        nums = self.input[0].split(' ')

        for i in range(0, 25):
            nums = [new_num for new_nums in [self.blink(num) for num in nums] for new_num in new_nums]

        return len(nums)

    # @answer(1234)
    def part_2(self) -> int:
        nums = self.input[0].split(' ')
        memory = {}

        def process_num(num):
            results = [num]
            print(results)
            for i in range(75):  # Call blink2 75 times
                print(i)
                results = [new_num for new_nums in [self.blink2(num, memory) for num in results] for new_num in new_nums]
            print(results)
            return results

        with ThreadPoolExecutor() as executor:
            results = list(executor.map(process_num, nums))

        # Flatten the results
        nums = [new_num for sublist in results for new_num in sublist]

        return len(nums)

    def blink(self, num: str):
        if num == '0':
            return ['1']
        elif len(num) % 2 == 0:
            return [str(int(num[:len(num)//2])), str(int(num[len(num)//2:]))]
        else:
            return [str(int(num) * 2024)]

    def blink2(self, num: str, memory: dict[str, str]):
        if num in memory:
            return memory[num]
        elif num == '0':
            memory[num] = ['1']
            return ['1']    
        elif len(num) % 2 == 0:
            memory[num] = [str(int(num[:len(num)//2])), str(int(num[len(num)//2:]))]
            return memory[num]
        else:
            memory[num] = [str(int(num) * 2024)]
            return memory[num]

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass