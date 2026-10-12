class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
    
        for token in tokens:
            if token in ("+", "-", "*", "/"):
                second = int(stack.pop())
                first = int(stack.pop())
                
                if token == '+':
                    res = first + second
                elif token == '-':
                    res = first - second
                elif token == '*':
                    res = first * second
                elif token == '/':
                    res = int(first / second)
                    
                stack.append(res)
            else:
                stack.append(token)
                
        return int(stack[0])
        