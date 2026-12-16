// Problem: Add Two Numbers
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/add-two-numbers/
// Solved on: 2026-12-16T04:17:08.874Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        p1=l1
        p2=l2
        carry=0
        sum=0
        dummy=ListNode(0)
        temp=dummy
        while p1 or p2 or carry:
            sum=carry
            if p1:
                sum+=p1.val
                p1=p1.next
            if p2:
                sum+=p2.val
                p2=p2.next
            carry=sum//10
            dig=sum%10
            temp.next=ListNode(dig)
            temp=temp.next
        return dummy.next





            

