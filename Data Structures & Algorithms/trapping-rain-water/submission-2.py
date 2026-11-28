class Solution:
    def trap(self, height: List[int]) -> int:
        # Method 1
        # n = len(height)
        # if n == 0: return 0
        # leftMax, rightMax = [0] * n, [0] * n
        # leftMax[0], rightMax[n - 1] = height[0], height[n - 1]

        # for i in range(1, n):
        #     leftMax[i] = max(leftMax[i - 1], height[i])
        # for i in range(n - 2, -1, -1):
        #     rightMax[i] = max(rightMax[i + 1], height[i])
        # return sum(min(leftMax[i], rightMax[i]) - height[i] for i in range(n))

        # Method 2
        if not height: return 0
        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]
        total = 0
        while l < r:
            if height[l] < height[r]:
                l += 1
                leftMax = max(leftMax, height[l])
                total += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                total += rightMax - height[r]
            print(total)
        return total













