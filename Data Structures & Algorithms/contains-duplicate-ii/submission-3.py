class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        vals = set()
        l = 0
        for r in range(len(nums)):
            if abs(r - l) > k:
                vals.remove(nums[l])
                l += 1
            if nums[r] in vals:
                return True
            vals.add(nums[r])
        return False
