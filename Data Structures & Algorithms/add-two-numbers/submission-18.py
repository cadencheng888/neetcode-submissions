# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0
        while l1 or l2 or carry:
            if l1:
                v1 = l1.val
            else:
                v1 = 0
            if l2:
                v2 = l2.val
            else:
                v2 = 0
            currValue = v1 + v2 + carry
            carry, digit = currValue // 10, currValue % 10
            curr.next = ListNode(digit)
            curr = curr.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next

        # 9
        # 9
        # 8 -> 1
        # iteration 1: currval = 18, carry = 1, digit = 8, null -> 8
        # iteration 2: currval = 1, carry = 0, currVal = 1, null -> 8 -> 1
