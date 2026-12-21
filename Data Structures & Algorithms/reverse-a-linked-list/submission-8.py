# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        
       
        # Iterative
        prev = None
        curr = head

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        
        return prev

    
    # Recursive
    def reverse(self, node):
        if not node.next:
            return node
        
        next = node.next
        head = self.reverse(node.next)
        next.next = node
        node.next = None
        return head

        