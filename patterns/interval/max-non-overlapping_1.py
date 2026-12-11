def eraseOverlapIntervals(intervals):
    intervals.sort(key=lambda x: x[1])  # faster
    count = 0
    end = intervals[0][1]
    for interval in intervals[1:]:
        if end <= interval[0]:
            end = interval[1]
        else:
            count += 1
    return count
