class Solution:
    def calPoints(self, operations: list[str]) -> int:
        array = []
        for op in operations:
            if op == "+":
                array.append(array[-1] + array[-2])
            elif op == "D":
                array.append(array[-1] * 2)
            elif op == "C":
                array.pop()
            else:
                array.append(int(op))
        
        return sum(array)