class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seen = set()
        repeated = set()
        for l in range(len(s) - 9):
            word = s[l:l + 10]
            if word in seen:
                repeated.add(word)
            else:
                seen.add(word)
        return list(repeated)

