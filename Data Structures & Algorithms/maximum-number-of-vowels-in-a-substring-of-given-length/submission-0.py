class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        max_vowels = 0
        vowels = 0
        vowel_set = {'a', 'e', 'i', 'o', 'u'}
        l = 0
        for r in range(len(s)):
            if s[r] in vowel_set:
                vowels += 1
            while r - l + 1 > k:
                if s[l] in vowel_set:
                    vowels -= 1
                l += 1
            max_vowels = max(max_vowels, vowels)
        return max_vowels