// Problem: Merge Two Sorted Lists
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/merge-two-sorted-lists/
// Solved on: 2027-01-02T16:58:09.297Z

# # Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        temp=dummy
        p1=list1
        p2=list2
        while p1!=None and p2!=None:
            if p1.val < p2.val:
                temp.next=p1
                p1=p1.next
                temp=temp.next
            else:
                temp.next=p2
                p2=p2.next
                temp=temp.next
        if p1!=None:
            temp.next=p1
           
        if p2!=None:
            temp.next=p2
            
        return dummy.next
                
        