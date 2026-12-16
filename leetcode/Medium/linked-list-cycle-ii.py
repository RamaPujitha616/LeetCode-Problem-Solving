// Problem: Linked List Cycle II
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/linked-list-cycle-ii/
// Solved on: 2026-12-16T05:12:37.170Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        lst=[]
        slow=head
        while(slow!=None):
            lst.append(slow)
            slow=slow.next
            if slow in lst:
                return slow      
        return None