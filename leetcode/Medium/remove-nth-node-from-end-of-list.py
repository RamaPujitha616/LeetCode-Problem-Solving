// Problem: Remove Nth Node From End of List
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
// Solved on: 2026-12-15T16:03:11.564Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, k: int) -> ListNode | None:
        c=0
        temp=head
        while temp!=None:
            c+=1
            temp=temp.next
        res=c-k
        if head is  None:
            return head
        if res==0:
                temp=head
                head=head.next
                del temp
                return head
        temp=head
        for i in range(res-1):
            if temp is None:
                return head
            temp=temp.next
        if temp is None or temp.next is None:
            return head
        deleteNode=temp.next
        temp.next=deleteNode.next
        del deleteNode
        return head



        