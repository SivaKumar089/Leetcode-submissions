class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res =[]

        for inter in intervals:
            if inter[0] > newInterval[1]:
                res.append(newInterval)
                newInterval = inter
            elif inter[1]  < newInterval[0]:
                res.append(inter)
            else:
                newInterval[0] = min(inter[0], newInterval[0])
                newInterval[1] = max(inter[1], newInterval[1])
        
        res.append(newInterval)
        return res