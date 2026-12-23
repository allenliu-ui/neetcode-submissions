class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        def is_anagram(s, p):
            return Counter(s) == Counter(p)

        res = []
        for i in range(len(s) - len(p) + 1):
            if is_anagram(s[i:i + len(p)], p):
                res.append(i)
        return res