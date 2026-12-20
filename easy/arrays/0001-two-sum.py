class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ostat = {}

        for i, num in enumerate(nums):
            ost = target - num
            if ost in ostat:
                return [ostat[ost], i]
            ostat[num] = i


# Time Complexity: O(N), так как проходим в худшем случае все элементы
# Space Complexity: O(N), так как создаём словарь = хеш таблицу остатков
