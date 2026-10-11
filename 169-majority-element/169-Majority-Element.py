class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counter = Counter(nums)

        threshold = len(nums) // 2

        for key, count in counter.items():
            if count > threshold:
                return key