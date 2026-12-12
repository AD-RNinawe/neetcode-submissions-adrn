class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res=0
        prev=intervals[0][1]
        for st,ed in intervals[1:]:
            if st>=prev:
                prev=ed
            else:
                res+=1
                prev=min(ed,prev)
        return res
        