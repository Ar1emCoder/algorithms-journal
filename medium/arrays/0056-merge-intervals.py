class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return []

        intervals = sorted(intervals, key=lambda x: x[0])
        merge = [intervals[0]]

        for start, end in intervals:
            last = merge[-1]
            if start <= last[1]:
                last[1] = max(end, last[1])
            else:
                merge.append([start, end])

        return merge


# Time Complexity: O(N log N)
# Space Complexity: O(N)
