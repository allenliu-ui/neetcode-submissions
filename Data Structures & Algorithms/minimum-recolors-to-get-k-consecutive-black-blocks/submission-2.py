class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        whites = 0
        for r in range(k):
            if blocks[r] == 'W':
                whites += 1
        changes = whites
        for r in range(k, len(blocks)):
            if blocks[r] == 'W':
                whites += 1
            while r - l + 1 > k:
                if blocks[l] == 'W':
                    whites -= 1
                l += 1
            changes = min(changes, whites)
        return changes
