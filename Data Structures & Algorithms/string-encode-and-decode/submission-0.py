class Solution:

    def encode(self, strs: List[str]) -> str:
        sz=""
        for i in strs:
            sz+=str(len(i))+","
        sz+="#"
        estr=""
        return sz+"".join(strs)


    def decode(self, s: str) -> List[str]:
        ashi=-1
        sz=[]
        ashi=s.index('#')
        sz = []
        for length in s[:ashi].split(","):
            if length:
                sz.append(int(length))

        res = []
        t = ashi + 1

        for length in sz:
            res.append(s[t:t + length])
            t += length

        return res
        


