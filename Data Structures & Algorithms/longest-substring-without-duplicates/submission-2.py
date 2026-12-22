class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        length = 0
        counts = {}
        for r in range(len(s)):
            counts[s[r]] = 1 + counts.get(s[r], 0)
            while counts[s[r]] > 1 and l <= r:
                counts[s[l]] = counts[s[l]] - 1
                l += 1
            length = max(length, r - l + 1)
        return length