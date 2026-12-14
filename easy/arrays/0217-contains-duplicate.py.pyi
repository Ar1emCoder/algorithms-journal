class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums) != len(set(nums))

# Time Complexity: O(N)
# Space Complexity: O(N)
