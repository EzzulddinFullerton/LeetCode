class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        candidates.sort()

        def backtrack(i, current_target, array):
            if current_target == 0:
                result.append(list(array))
                return
            
            for j in range(i, len(candidates)):
                if candidates[j] > current_target:
                    break
                
                array.append(candidates[j])
                backtrack(j, current_target - candidates[j], array)
                array.pop()
        
        backtrack(0, target, [])
        return result