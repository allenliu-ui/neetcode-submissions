class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        l = 0
        valid = {}
        max_len = 0
        for r in range(len(s)):
            valid[s[r]] = 1 + valid.get(s[r], 0)
            while len(valid.keys()) > 2:
                valid[s[l]] -= 1
                if valid[s[l]] == 0:
                    valid.pop(s[l])
                l += 1
            max_len = max(max_len, r - l + 1)
        return max_len