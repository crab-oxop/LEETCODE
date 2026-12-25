# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        curr2 = head.next
        curr1 = head
        while curr2 and curr2.next:
            curr1 = curr1.next
            curr2 = curr2.next.next
        revCurr = curr1.next
        curr1.next = None
        prev = None
        while revCurr:
            nxt = revCurr.next
            revCurr.next = prev
            prev = revCurr
            revCurr = nxt
        first = head
        second = prev
        while second: 
            frontTemp = first.next
            backTemp = second.next           
            first.next = second
            second.next = frontTemp
            first = frontTemp
            second = backTemp



        


        