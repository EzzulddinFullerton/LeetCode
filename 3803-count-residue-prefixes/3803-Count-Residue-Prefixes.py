class Solution:
    def residuePrefixes(self, s: str) -> int:
        residue = 0
        seen = set()
        prefix = []
        for char in s:
            prefix.append(char)
            if char not in seen:
                seen.add(char)
            if len(prefix) % 3 == len(seen):
                residue += 1
        
        return residue
        