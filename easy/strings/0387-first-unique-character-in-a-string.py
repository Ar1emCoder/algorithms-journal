from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        cnt_char = Counter(s)

        for i, char in enumerate(s):
            if cnt_char[char] == 1:
                return i

        return -1


# Time Complexity: O(N)
# Space Complexity: O(1)
