class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        remove = 0
        end = float('-inf')

        sorted_list = sorted(intervals, key = lambda x : x[1])

        for inter in sorted_list:
            if inter[0] >= end:
                end = inter[1]
            else:
                remove +=1
            
        return remove