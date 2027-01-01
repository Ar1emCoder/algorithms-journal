import heapq


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            y, x = -heapq.heappop(heap), -heapq.heappop(heap)

            if y != x:
                heapq.heappush(heap, -(y - x))

        return -heapq.heappop(heap) if heap else 0

        # Time Complexity: O(N log N) - при построении минимальной кучи
        # Space Complexity: O(N) - создаём доп массив с отрицательными числами для мин кучи (где минимальное на вершине)

        # НАИВНОЕ РЕШЕНИЕ:
        while len(stones) > 1:
            stones.sort()
            y, x = stones.pop(), stones.pop()
            target = y - x

            if target > 0:
                stones.append(target)

        return stones[0] if stones else 0


# Time Complexity: O(N² log N) - N итераций цикла, каждая сортировка O(N log N)
# Space Complexity: O(N) - sort() использует дополнительную память / сортированный массив
