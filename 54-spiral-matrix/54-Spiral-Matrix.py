class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ret = []
        while matrix:
            #1) add frist row/list of matrix
            ret += (matrix.pop(0))
            
            #2) append last element fo all lists in order
            if matrix and matrix[0]:
                for row in matrix:
                    ret.append(row.pop())
            
            #3) add revers of last row/list
            if matrix:
                ret += (matrix.pop()[::-1])
            
            #4) append first element of all rows/lists in reverse
            if matrix and matrix[0]:
                for row in matrix[::-1]:
                    ret.append(row.pop(0))
        return ret