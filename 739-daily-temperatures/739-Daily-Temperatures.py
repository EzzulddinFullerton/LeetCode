class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        output = [0] * n
        stack = []

        for i,temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                prev_temp, prev_index = stack.pop()
                output[prev_index] = i - prev_index
            stack.append((temp, i))
        return output