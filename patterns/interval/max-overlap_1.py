def maxOverlapIntervals(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()

    count, max_count = 0, 0
    for _, val in events:
        count += val
        max_count = max(count, max_count)

    return max_count
