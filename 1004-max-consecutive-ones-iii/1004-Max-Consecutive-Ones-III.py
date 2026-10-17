class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l = r = 0
        max_w = 0
        num_zeros = 0
        n = len(nums)
        while r <= n - 1:
            if nums[r] == 0:
                num_zeros += 1
            if num_zeros > k:
                while nums[l] != 0:
                    l += 1
                l += 1
                num_zeros -= 1
            max_w = max(max_w, r-l+1)
            r += 1
        
        return max_w