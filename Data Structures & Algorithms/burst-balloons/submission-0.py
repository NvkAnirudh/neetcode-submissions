class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        
        n = len(nums)
        # Add 1 to both ends of the list to handle edge cases.
        new_nums = [1] + nums + [1]
        # Create a DP table initialized to 0.
        dp = [[0] * (n + 2) for _ in range(n + 2)]
        
        # Iterate over the length of the subarray (interval) we are considering.
        # 'length' starts from 2 because we need at least one balloon between i and j.
        for length in range(2, n + 2):
            # i is the starting index of the interval.
            for i in range(0, n + 2 - length):
                j = i + length  # j is the ending index of the interval.
                # k is the index of the balloon to burst last in the interval (i, j).
                for k in range(i + 1, j):
                    # Calculate coins for this partition and update dp[i][j] if it's higher.
                    dp[i][j] = max(dp[i][j],
                                dp[i][k] + dp[k][j] + new_nums[i] * new_nums[k] * new_nums[j])
        
        # The answer is stored in dp[0][n+1] which covers the full range.
        return dp[0][n+1]

    
