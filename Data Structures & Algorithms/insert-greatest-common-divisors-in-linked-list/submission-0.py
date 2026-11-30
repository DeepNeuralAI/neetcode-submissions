# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def gcd(a, b):
            if b == 0:
                return a
            while b > 0:
                a, b = b, a % b
            
            return a
        
        curr = head
        while curr.next:
            v1, v2 = curr.val, curr.next.val
            newNode = ListNode(gcd(v1, v2), next = curr.next)
            curr.next = newNode
            curr = curr.next.next
        
        return head
        

        