class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s)+1) # +1 to store the value at dp[len(s)] as True
        dp[len(s)] = True

        for i in range(len(s)-1, -1, -1):
            for w in wordDict:
                if (i + len(w)) <= len(s) and s[i:i+len(w)] == w:
                    dp[i] = dp[i + len(w)] # 'i+' here to make sure the string after len(w)
                    # satisfies the condition and returns true
                if dp[i]:
                    break # because we dont have to check other words in wordDict
        return dp[0]
