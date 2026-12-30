# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6, slow = 0, fast = 0
        # slow = 1, fast = 2
        # slow = 2, fast = 4
        # slow = 3, fast = 6
        # head2 = 6 -> 5 -> 4 -> 3 -> None
        # head = 0 -> 1 -> 2 

        # find halfway point

        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # reverse second half
        prev, curr = None, slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
