class Solution:
    def check(self, nums: List[int]) -> bool:
        decreases = 0
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                decreases += 1
        if nums[len(nums) - 1] > nums[0]:
            decreases += 1
        return decreases == 1
