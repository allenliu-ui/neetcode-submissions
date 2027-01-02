class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        upper = min(nums) + len(nums) - 1
        seen = set(nums)
        if len(seen) != len(nums):
            return False
        for i in range(len(nums)):
            if nums[i] > upper:
                return False
        return True