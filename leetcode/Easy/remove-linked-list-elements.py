// Problem: Remove Linked List Elements
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/remove-linked-list-elements/
// Solved on: 2026-12-15T16:52:57.181Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        temp=head
        d=[]
        while  temp!=None:
            if temp.val!=val:
                d.append(temp.val) 
            temp=temp.next
        dummy = ListNode(0)
        tail = dummy

        for i in d:
            tail.next = ListNode(i)
            tail = tail.next

        return dummy.next