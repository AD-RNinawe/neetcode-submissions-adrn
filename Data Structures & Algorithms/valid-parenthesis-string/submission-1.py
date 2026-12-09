class Solution:
    def checkValidString(self, s: str) -> bool:
        lmn,lmx=0,0
        for c in s:
            if c=="(":
                lmn,lmx=lmn+1,lmx+1
            elif c==")":
                lmn,lmx=lmn-1,lmx-1
            else:
                lmn,lmx=lmn-1,lmx+1
            if lmx<0:
                return False
            if lmn<0:
                lmn=0
        return lmn==0
