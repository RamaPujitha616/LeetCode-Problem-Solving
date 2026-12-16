// Problem: Convert Binary Number in a Linked List to Integer
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/
// Solved on: 2026-12-16T16:05:09.005Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        d=[]
        if head==None:
            return 0
        temp=head
        while temp!=None:
            d.append(temp.val)
            temp=temp.next
        result=0
        for i in d:
            result = result * 2 + i
        return result
        



        