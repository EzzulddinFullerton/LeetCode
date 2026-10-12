class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        array = list(s)
    
        for i in range(0, len(array), 2 * k):
            array[i : i + k] = reversed(array[i : i + k])
        
        return "".join(array)