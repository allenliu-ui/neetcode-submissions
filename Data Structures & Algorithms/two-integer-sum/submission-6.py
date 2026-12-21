class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        additions = {}
        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder in additions:
                return [additions[remainder], i]
            else:
                additions[nums[i]] = i
         