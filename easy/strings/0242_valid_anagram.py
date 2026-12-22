from collections import Counter


class Solution:
    # Решение 1: через Counter (Pythonic, O(n))
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)

    # Решение 2: вручную через dict (понимание хеш-таблиц)
    def isAnagram_manual(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1

        for char in t:
            if char not in freq or freq[char] == 0:
                return False
            freq[char] -= 1

        return True


# Time Complexity: O(N) - проходим по словарю
# Space Complexity: O(N) - создаём словарь количества букв
