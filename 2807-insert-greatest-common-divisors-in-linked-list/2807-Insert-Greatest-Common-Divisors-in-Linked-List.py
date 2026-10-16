# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head.next
        prev = head

        while cur:
            common_div = ListNode(math.gcd(cur.val, prev.val))
            prev.next = common_div
            common_div.next = cur
            prev = cur
            cur = cur.next
        return head