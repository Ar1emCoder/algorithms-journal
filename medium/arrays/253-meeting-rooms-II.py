def meetings(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0

    starts = sorted(i[0] for i in intervals)
    ends = sorted(i[1] for i in intervals)

    rooms = 0
    j = 0  # указатель для ends

    for start in starts:
        if start < ends[j]:
            rooms += 1
        else:
            j += 1

    return rooms


if __name__ == "__main__":
    print(meetings([[0, 30], [5, 10], [15, 20], [30, 41]]))
    assert meetings([[0, 30], [5, 10], [15, 20], [30, 41]]) == 2


# Time Complexity: O(N log N)
# Space Complexity: O(N)
