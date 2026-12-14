class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        lp=0
        rp  =len(nums)-1
        i=0

        while i<=rp:
            if nums[i]==0:
                nums[i],nums[lp]=nums[lp],nums[i]
                lp+=1
                i+=1
            elif nums[i]==2:
                nums[i],nums[rp]=nums[rp],nums[i]
                rp-=1
            else:
                i+=1
        return nums
        