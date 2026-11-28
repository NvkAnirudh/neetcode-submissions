class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            firstLargest = heapq.heappop(stones)
            secondLargest = heapq.heappop(stones)
            if secondLargest > firstLargest:
                heapq.heappush(stones, firstLargest - secondLargest)

        # if stones is empty
        stones.append(0)
        return abs(stones[0])