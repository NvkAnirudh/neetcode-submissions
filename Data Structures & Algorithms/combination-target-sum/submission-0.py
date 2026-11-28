class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # O(2**target)
        res = []

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return

            # Decision to include the current number in the next iterations
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])

            # Decision to NOT include the current number in any of the next iterations
            # (move i ahead)
            cur.pop()
            dfs(i + 1, cur, total)
        
        dfs(0,[],0)
        return res