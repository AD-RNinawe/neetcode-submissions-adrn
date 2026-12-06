class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        m=groupSize
        if len(hand)%m!=0:
            return False
        cnt=Counter(hand)
        for num in hand:
            st=num
            while cnt[st-1]:
                st-=1
            while st<=num:
                while cnt[st]:
                    for i in range(st,st+m):
                        if not cnt[i]:
                            return False
                        cnt[i]-=1
                st+=1
        return True
        