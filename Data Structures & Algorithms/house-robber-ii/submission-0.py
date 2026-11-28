class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        else:
            return max(self.hr1(nums[1:]), self.hr1(nums[:-1]))


    def hr1(self, a):
        r1, r2 = 0, 0

        for n in a:
            temp = max(n+r1, r2)
            r1 = r2
            r2 = temp
        return r2