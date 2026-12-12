class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string)) + "#" + string
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        pos, length = 0, 0
        while pos < len(s):
            curr = ""
            while s[pos] != "#":
                curr += s[pos]
                pos += 1
            length = 0 if curr == "" else int(curr)
            curr = ""
            for _ in range(length):
                pos += 1
                curr += s[pos]
            pos += 1
            res.append(curr)
        return res



        

            
            
            
            

            
        




