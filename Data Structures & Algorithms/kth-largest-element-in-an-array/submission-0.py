class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quickS(l, r):
            pivot, p = nums[r], l
            for i in range(l, r):
                if nums[i] <= pivot:
                    nums[i], nums[p] = nums[p], nums[i]
                    p += 1
            nums[p], nums[r] = nums[r], nums[p]

            if k < p: return quickS(l, p - 1)
            elif k > p: return quickS(p + 1, r)
            else: return nums[p]
        return quickS(0, len(nums) - 1)