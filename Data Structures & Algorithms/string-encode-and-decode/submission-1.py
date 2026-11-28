class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ''
        for s in strs:
            string += str(len(s)) + '#' + s
        return string

    def decode(self, s: str) -> List[str]:
        res, i = [], 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            res.append(s[j + 1: j+ 1 + length])
            i = j + 1 + length
        return res

        
        # while i < len(s):
        #     if s[i + 1] == '#':
        #         length = int(s[i])
        #         res.append(s[i + 2: i + 2 + length])
        #         i = i + 2 + length
        # return res


            