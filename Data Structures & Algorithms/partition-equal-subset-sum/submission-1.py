class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        target = sum(nums) // 2
        dp = set()
        dp.add(0) # we choose or dont choose first element - 0 is if we dont choose
        for i in range(len(nums)):
            newdp = dp.copy()
            for t in dp:
                newdp.add(t + nums[i])
            dp = newdp
            print(dp)
        return True if target in dp else False