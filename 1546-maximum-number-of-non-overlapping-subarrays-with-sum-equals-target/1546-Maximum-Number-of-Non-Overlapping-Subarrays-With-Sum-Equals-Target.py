class Solution:
    def maxNonOverlapping(self, nums: list[int], target: int) -> int:
        prefix_sum = 0
        seen_sums = set([0])
        count = 0

        for num in nums:
            prefix_sum += num
            if prefix_sum - target in seen_sums:
                count += 1
                prefix_sum = 0
                seen_sums = set([0])
            else:
                seen_sums.add(prefix_sum)
        return count
