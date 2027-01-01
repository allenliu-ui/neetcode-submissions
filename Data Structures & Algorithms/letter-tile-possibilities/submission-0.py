class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        tile = list(tiles)
        counts = Counter(tile)
        def dfs(counts):
            total = 0
            for letter in counts:
                if counts[letter] > 0:
                    counts[letter] -= 1
                    total += 1 + dfs(counts)
                    counts[letter] += 1
            return total
        return dfs(counts)



