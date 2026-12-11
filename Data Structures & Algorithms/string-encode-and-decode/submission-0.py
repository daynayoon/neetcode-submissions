class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        # s = 5#Hello5#World
        res = []
        i = 0
        while i < len(s):
            # read the first # and get the length of s, and read the s
            j = s.find("#", i)
            n = int(s[i:j])
            res.append(s[j+1 : j+1+n])
            i = j + 1 + n
        return res