class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        min_cap = max(weights)
        max_cap = sum(weights)

        while min_cap < max_cap:
            mid = min_cap + (max_cap - min_cap) // 2
            d = 1
            total = 0
            for weight in weights:
                if total + weight > mid:
                    d += 1
                    total = 0
                total += weight
            
            if d > days:
                min_cap = mid + 1
            else:
                max_cap = mid
        
        return min_cap

