class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0 
        givenChars = {}
        length = 0
        max_f = 0
        for r in range(len(s)):
            givenChars[s[r]] = 1 + givenChars.get(s[r], 0)
            max_f = max(max_f, givenChars[s[r]])
            if r - l + 1 - max_f > k:
                givenChars[s[l]] -= 1
                l += 1
            length = max(length, r - l + 1)
        return length