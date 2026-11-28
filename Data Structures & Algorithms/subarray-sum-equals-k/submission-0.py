class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        l,r=0,0
        hmap={0:1}
        cnt=0
        cursum=0
        while r<len(nums):
            cursum+=nums[r]
            if cursum-k in hmap:
                cnt+=hmap[cursum-k]
            hmap[cursum]=1+hmap.get(cursum,0)
            r+=1
        return cnt
            