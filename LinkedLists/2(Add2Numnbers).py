#Leetcode 2
#Add Two Numbers
#medium

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry
            carry = total // 10

            curr.next = ListNode(total % 10)
            curr = curr.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next


def create_linked_list(arr):
    dummy = ListNode()
    curr = dummy

    for num in arr:
        curr.next = ListNode(num)
        curr = curr.next

    return dummy.next


def print_linked_list(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")


# Test
l1 = create_linked_list([2, 4, 3])
l2 = create_linked_list([5, 6, 4])

ans = Solution().addTwoNumbers(l1, l2)
print_linked_list(ans)

# Time Complexity: O(max(m, n)) where m and n are the lengths of the two linked lists. We traverse both lists once.
# Space Complexity: O(max(m, n)) for the new linked list that we create to