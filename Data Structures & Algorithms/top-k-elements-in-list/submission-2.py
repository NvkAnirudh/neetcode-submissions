class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        counts = {}
        # since we are counting frequencies, 0 index will not be used as no 
        # number will have 0 frequency, hence the '+1' below
        freq = [[] for i in range(len(nums)+1)]

        for n in nums:
            counts[n] = 1 + counts.get(n, 0)
        for n,v in counts.items():
            freq[v].append(n)
        
        for i in range(len(freq)-1, 0, -1):
            for n in freq[i]:
                res.append(n)
                # checking if res has 'k' elements
                if len(res) == k:
                    return res