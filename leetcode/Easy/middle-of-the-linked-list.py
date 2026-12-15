// Problem: Middle of the Linked List
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/middle-of-the-linked-list/
// Solved on: 2026-12-15T06:45:55.910Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow=head
        fast=head
        while (fast!=None and fast.next!=None):
            fast=fast.next.next
            slow=slow.next
        return slow
        

    

        