class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxs,currs=nums[0],0
        for num in nums:
            if currs<0:
                currs=0
            currs+=num
            maxs=max(maxs,currs)
        return maxs