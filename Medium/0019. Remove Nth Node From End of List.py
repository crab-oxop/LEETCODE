# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        node = head
        counter = 0
        while node:
            node = node.next
            counter += 1
        print(counter - n)
        node1 = head
        for i in range (counter - n-1):
            print(node1)
            node1 = node1.next
        if(counter == n):
            head = head.next
        else:
            node1.next = node1.next.next
        return head
        


        