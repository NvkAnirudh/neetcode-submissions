class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.normalRob(nums[1:]), self.normalRob(nums[:-1]))

    def normalRob(self, nums):
        rob1, rob2 = 0, 0
        for n in nums:
            temp = max(n + rob1, rob2)
            rob1 = rob2
            rob2 = temp
        return rob2