class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]
        for val, freq in count.items():
            buckets[freq].append(val)
        
        res = []
        for freq in range(len(buckets) - 1, 0, -1):
            for val in buckets[freq]:
                res.append(val)
                if len(res) == k:
                    return res
        
