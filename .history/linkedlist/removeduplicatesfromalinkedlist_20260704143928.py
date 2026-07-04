'''# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None or head.next is None:
            return None

        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = slow.next

        return head'''
        
        
        
        
        
"""class Solution:
    def removeDuplicates(self, head):
        curr = head
        while curr:
            run = curr
            while run.next:
                if run.next.data == curr.data:
                    run.next = run.next.next
                else:
                    run = run.next
            curr = curr.next
        return head"""
        
        
        