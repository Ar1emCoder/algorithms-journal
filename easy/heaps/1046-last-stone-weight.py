class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            y, x = stones.pop(), stones.pop()
            target = y - x

            if target > 0:
                stones.append(target)

        return stones[0] if stones else 0


# Time Complexity: O(N² log N) - N итераций цикла, каждая сортировка O(N log N)
# Space Complexity: O(N) - sort() использует дополнительную память / сортированный массив
