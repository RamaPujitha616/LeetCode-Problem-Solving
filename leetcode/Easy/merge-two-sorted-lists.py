// Problem: Merge Two Sorted Lists
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/merge-two-sorted-lists/
// Solved on: 2026-12-15T16:28:21.514Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        lst = []
        p1 = list1
        p2 = list2
        while p1!=None:
            lst.append(p1.val)
            p1 = p1.next
        while p2!=None:
            lst.append(p2.val)
            p2 = p2.next
        lst.sort()
        dummy = ListNode(0)
        temp = dummy
        for i in lst:
            temp.next = ListNode(i)
            temp = temp.next
        return dummy.next
