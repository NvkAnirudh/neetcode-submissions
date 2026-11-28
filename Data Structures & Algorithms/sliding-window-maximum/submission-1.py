class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Solution - 1
        # O(k*(n-k+1)) - n-k+1 windows
        # l, r = 0, k
        # res = []

        # while r <= len(nums):
        #     res.append(max(nums[l:r]))
        #     l += 1
        #     r += 1
        # return res

        # Solution - 2
        # O(n)
        q = deque()
        l, r = 0, 0
        res = []

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()
            
            if (r + 1) >= k:
                res.append(nums[q[0]])
                l += 1
            r += 1
        return res
