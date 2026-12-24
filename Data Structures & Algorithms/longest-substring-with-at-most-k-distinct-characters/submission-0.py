class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        valid = {}
        l = 0
        max_len = 0
        for r in range(len(s)):
            valid[s[r]] = 1 + valid.get(s[r], 0)
            if len(valid) > k:
                valid[s[l]] -= 1
                if valid[s[l]] == 0:
                    valid.pop(s[l])
                l += 1
            max_len = max(max_len, r - l + 1)
        return max_len