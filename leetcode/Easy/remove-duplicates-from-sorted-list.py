// Problem: Remove Duplicates from Sorted List
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/remove-duplicates-from-sorted-list/
// Solved on: 2026-12-15T16:41:41.157Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        temp=head
        d=[]
        while temp!=None:
            if temp.val not in d:
                d.append(temp.val)
            temp=temp.next
        dummy = ListNode(0)
        temp = dummy

        for i in d:
            temp.next = ListNode(i)
            temp = temp.next

        return dummy.next
