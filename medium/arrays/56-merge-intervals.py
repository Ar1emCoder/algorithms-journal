class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return []

        itrv = sorted(intervals, key=lambda x: x[0])
        result = [itrv[0]]

        for start, end in itrv[1:]:
            last = result[-1]
            if start <= last[1]:
                last[1] = max(last[1], end)
            else:
                result.append([start, end])

        return result


# Time Complexity: O(N log N)
# Space Complexity: O(N)
