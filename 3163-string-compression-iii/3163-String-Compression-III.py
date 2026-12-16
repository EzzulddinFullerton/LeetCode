class Solution:
    def compressedString(self, word: str) -> str:
        if len(word) == 1:
            return f"1{word}"
        
        left, right = 0, 0
        res = []

        while left < len(word):
            char = word[left]

            if right + 1 < len(word) and word[right + 1] == char:
                right += 1
                continue
            
            length = right - left + 1
            chunks = length // 9
            for _ in range(chunks):
                res.append(f"9{char}")
            leftover = length % 9
            if leftover > 0:
                res.append(f"{leftover}{char}")
            left = right + 1
            right = left
        
        return "".join(res)