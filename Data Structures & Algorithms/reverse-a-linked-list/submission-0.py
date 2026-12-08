# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Base case
        if not head:
            return None

        print(f'Val: {head.val}')
        if head.next:
            print(f'head.next {head.next.val}')
        else:
            print(f'head.next None')

        newHead = head
        if head.next:
            newHead = self.reverseList(head.next)
            print(f'new head: {newHead.val}')
            # Set head to self temporarily
            head.next.next = head

        # Undoes loop 
        head.next = None

        return newHead