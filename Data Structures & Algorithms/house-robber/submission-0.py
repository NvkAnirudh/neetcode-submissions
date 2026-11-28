class Solution:
    def rob(self, nums: List[int]) -> int:
        r1, r2 = 0, 0 

        for n in nums:
            temp = max(r2, n+r1) # r2 if not robbing n, n+r1 if robbing n
            r1 = r2
            r2 = temp
        return r2