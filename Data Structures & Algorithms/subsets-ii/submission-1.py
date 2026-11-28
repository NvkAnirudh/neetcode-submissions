class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        cur = []
        def dfs(i, cur):
            if i == len(nums):
                res.append(cur.copy())
                return
            
            # include candidates[i]
            cur.append(nums[i])
            dfs(i + 1, cur)
            cur.pop()

            # skip candidates[i]
            # if the input is [1,1,1,1,2], then we have to skip all the 1's and 
            # go to the last 1 because including all other 1s would create duplicate
            # combinations
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(i + 1, cur)
        
        dfs(0, [])
        return res
