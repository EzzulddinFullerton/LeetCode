class Solution:
    def fib(self, n: int) -> int:
        memo = {0:0, 1:1}
        def fibonacci(n):
            if n == 0:
                return memo[0]
            if n == 1:
                return memo[1]
            if n not in memo:
                memo[n] = fibonacci(n-1) + fibonacci(n-2)

            
            return memo[n]
        return fibonacci(n)