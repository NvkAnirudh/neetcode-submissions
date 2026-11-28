class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time: nlogn
        return sorted(s) == sorted(t)
        