class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r=0,0
        maxl=0
        fmap={}
        maxf=0
        while r<len(s):
            fmap[s[r]]=1+fmap.get(s[r],0)
            maxf=max(fmap[s[r]],maxf)
    
            while (r-l+1)-maxf>k:
                fmap[s[l]]-=1
                l+=1
            maxl = max(maxl, r - l + 1)

            r+=1
        return maxl



