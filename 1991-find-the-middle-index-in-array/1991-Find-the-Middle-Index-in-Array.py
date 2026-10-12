class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        total_sum = sum(nums)
        prefix = 0

        for i, num in enumerate(nums):
            if prefix == (total_sum - prefix - num):
                return i
            prefix += num
        return -1