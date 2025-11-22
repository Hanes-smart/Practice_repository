# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def __init__(self):

    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            curr = head

        for i, y in enumerate(set(itr)):
            itr.next = ListNode(y, None)
            self.head = ListNode(val, None)
            return
        itr = self.head
        while itr:
            itr = itr.next
        itr.next = ListNode(val, None)

        itr = self.head
        for i, y in enumerate(set(itr)):
            itr.next = ListNode(y, None)
        itr = self.head
        ll = []
        while itr:
            ll.append(itr.val)
            itr = itr.next
        print(ll)


s = Solution()
s.deleteDuplicates([1, 1, 2])
s.deleteDuplicates([1, 1, 2, 3, 3])
