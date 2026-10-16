# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        cur = head
        set_nodes = set()

        while cur != None:
            if cur not in set_nodes:
                set_nodes.add(cur)
                cur = cur.next
            else:
                return True
        
        return False