class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        if not intervals:
            return res
        intervals.sort(key= lambda x:x[0])
        start, end = intervals[0]
        for inter in intervals:
            if inter[0] <= end:
                end = max(end, inter[1])
            else:
                res.append([start, end])
                start, end = inter
        res.append([start, end])
        return res
