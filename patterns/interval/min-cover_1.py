def intervalCovering(intervals, time) -> int:
    intervals.sort()  # O(N log N)
    num_intervals = 0
    end = 0
    i = 0
    while end < time:
        max_end = end
        while i < len(intervals) and intervals[i][0] <= end:
            max_end = max(max_end, intervals[i][1])
            i += 1

        if max_end == end:
            return -1
        end = max_end
        num_intervals += 1

    return num_intervals
