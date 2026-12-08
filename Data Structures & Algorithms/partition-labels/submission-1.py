class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastidx={}
        for i,c in enumerate(s):
            lastidx[c]=i
        res=[]
        sz=ed=0
        for i,c in enumerate(s):
            sz+=1
            ed=max(ed,lastidx[c])
            if i==ed:
                res.append(sz)
                sz=0
        return res 