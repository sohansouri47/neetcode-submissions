class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1)>len(s2):
            return False

        l=0
        s1_map={}
        s2_map={}
        

        for i in range(len(s1)):
            s1_map[s1[i]]=1+s1_map.get(s1[i],0)
            s2_map[s2[i]]=1+s2_map.get(s2[i],0)
        
        

        for i in range(len(s1),len(s2)):

            if s1_map==s2_map:
                return True
            
            s2_map[s2[i]]=1+ s2_map.get(s2[i],0)
            s2_map[s2[l]]=s2_map.get(s2[l],0)-1

            if s2_map[s2[l]] == 0:
                del s2_map[s2[l]]
            
            l+=1
        
        return s1_map == s2_map
            





        