# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        extra = 0
        check = 0
        t1 = l1
        t2 = l2        
        lag = 0
        while t1 and t2:
            sum = t1.val + t2.val + extra
            t1.val = sum % 10
            t2.val = sum % 10
            extra = sum // 10
            lag = t1
            t1 = t1.next
            t2 = t2.next
        while t1:
            sum = t1.val + extra
            t1.val = sum % 10
            extra = sum // 10
            lag = t1
            t1 = t1.next   
        while t2:
            sum = t2.val + extra
            t2.val = sum % 10
            extra = sum // 10
            lag = t2
            t2 = t2.next
            check = 2
        if extra != 0:
            lag.next = ListNode(1)
        if(check == 2):
            return l2
        return l1


