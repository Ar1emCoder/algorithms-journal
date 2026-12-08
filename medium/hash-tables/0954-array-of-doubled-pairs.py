from collections import Counter


class Solution:
    def canReorderDoubled(self, arr: list[int]) -> bool:
        cnt = Counter(arr)  # Cчётчик частот
        for x in sorted(cnt, key=abs):  # Сортируем по модулю
            if cnt[x] == 0:
                continue

            needed_pairs = cnt[x]
            if cnt[2 * x] < needed_pairs:
                return False
            cnt[2 * x] -= needed_pairs

        return True


# Time Complexity: O(N log N) — из-за сортировки уникальных элементов по модулю (sorted).
# Space Complexity: O(N) — для хранения словаря частот (Counter) и списка уникальных ключей.
