"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        """
        Input: any number of meetings, of roughly any amount of time
        not sorted
        we cannot have any overlap except for the boundaries which can be equal

        initial thinking:
        approach 1: we do sort
        if we have the meeting interval of the preceding meeting overlap with the next meeting, we can return false

        approach 2: no sorting
        we have an array from the first start time to the last end time
        [0]xn where n is last-first
        if we see a meeting from [5,15]
        we block it in our meeting array
        [0,0,0,0,1,1,1,1,1,1,1...]
        """

        intervals.sort(key=lambda i: i.start)
        for i, j in enumerate(intervals):
            if i == 0:
                continue
            if j.start < intervals[i-1].end:
                return False
        return True