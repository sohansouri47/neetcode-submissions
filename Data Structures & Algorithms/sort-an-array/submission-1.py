class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_helper(nums,l,mid,r):
            i,j=0,0
            k=l
            left=nums[l:mid+1]
            right=nums[mid+1:r+1]
            while i<len(left) and j<len(right):
                if left[i]<=right[j]:
                    nums[k]=left[i]
                    i+=1
                else:
                    nums[k]=right[j]
                    j+=1
                k+=1
            while i<len(left):
                nums[k]=left[i]
                i+=1
                k+=1
            while j<len(right):
                nums[k]=right[j]
                j+=1
                k+=1

            




        l,r=0,len(nums)
        def merge_sort(nums,l,r):
            if l==r:
                return nums
            
            mid=(l+r)//2
            merge_sort(nums,l,mid)
            merge_sort(nums,mid+1,r)
            merge_helper(nums,l,mid,r)
        
        merge_sort(nums,0,len(nums)-1)
        return nums