import math

num = round(2147483647/2)
print(num)
count =6
count = math.ceil(count/2) +1
print(count)

# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def middleNode(self, head):
        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next
        count = (count // 2)

        while (count) != 0 and head:  # removing the before elements
            head = head.next
            count -= 1
        return head

