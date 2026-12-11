class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        max_val=max(interval[0] for interval in intervals)
        mp=[0]*(max_val+1)
        for st,ed in intervals:
            mp[st]=max(ed+1,mp[st])
        res=[]
        have=-1
        interval_start=-1
        for i in range(len(mp)):
            if mp[i]!=0:
                if interval_start==-1:
                    interval_start=i
                have=max(mp[i]-1,have)
            if have==i:
                res.append([interval_start,have])
                have=-1
                interval_start=-1
        if interval_start!=-1:
            res.append([interval_start,have])
        return res
            