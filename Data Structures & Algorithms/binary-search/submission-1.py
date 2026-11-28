class Solution:
    def binarySearch(self, l, r, nums, target):
        if l > r:
            return -1
        
        mid = (l + r) // 2
        if target == nums[mid]:
            return mid
        elif target < nums[mid]:
            return self.binarySearch(l, mid - 1, nums, target)
        return self.binarySearch(mid + 1, r, nums, target)

    def search(self, nums: List[int], target: int) -> int:
        # Recursive
        # return self.binarySearch(0, len(nums) - 1, nums, target)

        # iterative
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                r = mid - 1
            else:
                l = mid + 1
        return -1