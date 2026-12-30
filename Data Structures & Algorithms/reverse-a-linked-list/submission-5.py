# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 1 -> 2 -> 3 -> None
        # prev = None, curr = 1
        # nextNode = 2 -> 3, 1->None, prev = 1 -> None, curr = 2
        # curr = 2, nextNode = 3, prev = 2 -> 1 -> None, curr = 3
        # curr = 3, nextNode = None, prev = 3 -> 2 -> 1 -> None, curr = None

        prev = None
        curr = head
        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode
        return prev