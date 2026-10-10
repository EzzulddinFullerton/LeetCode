class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        queue = deque(s)
        pointer_s = 0
        pointer_t = 0

        while queue and pointer_t != len(t):
            if queue[pointer_s] == t[pointer_t]:
                queue.popleft()
                pointer_t += 1
            else:
                pointer_t += 1
        
        if not queue:
            return True
        return False

