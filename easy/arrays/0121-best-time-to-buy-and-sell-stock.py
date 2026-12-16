class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        max_prib = 0

        for price in prices:
            max_prib = max(max_prib, price - min_price)
            min_price = min(min_price, price)

        return max_prib


# Time Complexity: O(n) - один проход по массиву
# Space Complexity: O(1) - две переменные
