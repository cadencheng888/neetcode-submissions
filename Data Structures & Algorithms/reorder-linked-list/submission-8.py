# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #  0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 => 0 -> 6 -> 1 -> 5 -> 2 -> 4 -> 3
        # list_dict = {0:Node(0),1:Node(1),2:Node(2),3:Node(3),4:Node(4),5:Node(5),6:Node(6)}
        # dummy = None, n = 7
        # i = 0, None -> Node(0), left = 1
        # i = 1, None -> Node(0) -> Node(6), right = 5
        # i = 2, None -> Node(0) -> Node(6) -> Node(1), left = 2
        # i = 3, None -> Node(0) -> Node(6) -> Node(1) -> Node(5), right = 4
        # i = 4, None -> Node(0) -> Node(6) -> Node(1) -> Node(5) -> Node(2), left = 3
        # i = 5, None -> Node(0) -> Node(6) -> Node(1) -> Node(5) -> Node(2) -> Node(3) right = 3
        
        list_dict = {}
        curr = head
        i = 0
        while curr:
            list_dict[i] = curr
            i += 1
            curr = curr.next

        n = len(list_dict)
        dummy = ListNode()
        reordered = dummy
        index = 0
        left, right = 0, n - 1
        while left <= right:
            if index % 2 == 0:
                reordered.next = list_dict[left]
                left += 1
            elif index % 2 == 1:
                reordered.next = list_dict[right]
                right -= 1
            index += 1
            reordered = reordered.next
        reordered.next = None
        head = dummy.next
            