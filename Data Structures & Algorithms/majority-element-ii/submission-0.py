class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dicts={}

        for i in nums:
            dicts[i]=1+dicts.get(i,0)
        res=[]
        for i in dicts:
            if dicts[i]>len(nums)//3:
                res.append(i)
        if res:
            return res 
        else:
            return []
        
        