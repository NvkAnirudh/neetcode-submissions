class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_ = set(nums) # to remove duplicates
        longest = 0

        for n in set_:
            if n - 1 not in set_:
                length = 1
                while n + length in set_:
                    length += 1
                longest = max(length, longest)
        return longest