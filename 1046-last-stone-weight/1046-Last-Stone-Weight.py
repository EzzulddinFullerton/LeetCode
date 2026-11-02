import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heapq.heapify_max(stones)
        
        while len(stones) > 1:
            largest = heapq.heappop_max(stones)
            next_largest = heapq.heappop_max(stones)

            if largest != next_largest:
                heapq.heappush_max(stones, largest - next_largest)
        
        if len(stones) == 1:
            return heapq.heappop_max(stones)
        else:
            return 0