class Solution:
    def compress(self, chars: list[str]) -> int:
        s = "".join(chars)
        if len(chars) == 1:
            return 1
        
        left, right = 0, 0

        res = []
        while left < len(s):
            char = s[left]

            if right + 1 < len(s) and s[right + 1] == char:
                right += 1
                continue
            
            length = right - left + 1
            res.append(char)
            if length > 1:
                for digit in str(length):
                    res.append(digit)
            left = right + 1
            right = left
        chars[:] = res
        return len(chars)