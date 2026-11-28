class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}
        if len(s) != len(t):
            return False

        for c in s:
            count[c] = count.get(c, 0) + 1
        
        for c in t:
            if c not in count or count.get(c, 0) == 0:
                return False
            count[c] = count.get(c, 0) - 1
        
        return True