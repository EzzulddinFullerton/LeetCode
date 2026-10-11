class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        sett = {'}':'{', ')':'(', ']':'['}
        
        for char in s:
            if char not in sett:
                stack.append(char)
            elif stack and sett[char] == stack[-1]:
                stack.pop()
            else:
                return False
        return not stack