class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)

        # calculating prefixes of every element
        for i in range(1, len(nums)):
            res[i] = res[i-1]*nums[i-1]
        
        # calculating postfix and eventual result
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res