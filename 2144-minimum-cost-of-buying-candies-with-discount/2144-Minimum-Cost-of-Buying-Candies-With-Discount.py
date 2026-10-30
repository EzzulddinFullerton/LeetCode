class Solution:
    def minimumCost(self, cost: list[int]) -> int:
        cost.sort()
        amount = 0
        indexed_twice = 0

        while cost:
            if indexed_twice == 2:
                indexed_twice = 0
                cost.pop()
                continue
            amount += cost.pop()
            indexed_twice += 1
        return amount