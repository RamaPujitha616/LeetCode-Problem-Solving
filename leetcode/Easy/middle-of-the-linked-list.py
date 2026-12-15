// Problem: Middle of the Linked List
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/middle-of-the-linked-list/
// Solved on: 2026-12-15T06:36:09.912Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        len=0
        temp=head
        while temp!=None:
            len+=1
            temp=temp.next
        mid=len//2
        temp1=head
        for i in range(mid):
            temp1=temp1.next
        return temp1    
    

        