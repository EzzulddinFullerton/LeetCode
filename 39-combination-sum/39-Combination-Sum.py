class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        def recursion(i, target, array):
            if i == len(candidates):
                if sum(array) == target:
                    result.append(array.copy())
                return
            if sum(array) == target:
                result.append(array.copy())
                return
            if sum(array) > target:
                return
            array.append(candidates[i])
            recursion(i, target, array)
            array.pop()
            recursion(i + 1, target, array)
        
        recursion(0, target, [])
        return result