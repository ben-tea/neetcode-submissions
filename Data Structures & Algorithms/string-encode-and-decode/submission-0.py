class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += string + "#@";
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        curr = ""
        i = 0
        while i < len(s) - 1:
            if s[i] == "#" and s[i + 1] == "@":
                res.append(curr)
                curr = ""
                i += 1;
            else:
                curr += s[i]
            i += 1;
        return res

