"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals: return 0
        min_start, max_end = intervals[0].start, intervals[0].end
        for interval in intervals:
            min_start = min(min_start, interval.start)
            max_end = max(max_end, interval.end)

        frame = [0] * (max_end - min_start + 1)
        for interval in intervals:
            frame[interval.start - min_start] += 1
            frame[interval.end - min_start] -= 1
        
        current, res = 0, 0
        for i in frame:
            current += i
            res = max(res, current)

        return res