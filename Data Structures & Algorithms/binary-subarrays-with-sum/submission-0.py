class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        def at_most(limit):
            if limit < 0:
                return 0
            l = 0
            total = 0
            result = 0
            for r, val in enumerate(nums):
                total += val
                while total > limit:
                    total -= nums[l]
                    l += 1
                result += r - l + 1
            return result
        return at_most(goal) - at_most(goal - 1)