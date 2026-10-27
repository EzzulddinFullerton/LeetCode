class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        res = []

        for row in range(m):
            if row == 0:
                res.append("." * n)
            else:
                res.append("#" * (n - 1) + ".")


        return res