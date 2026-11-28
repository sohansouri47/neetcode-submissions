class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        h=0
        mh=0
        while l<r:
            h=(r-l) * (min(heights[l],heights[r]))
            mh=max(h,mh)
            # print(mh,h)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return mh

        