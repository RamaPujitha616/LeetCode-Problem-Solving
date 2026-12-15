// Problem: Linked List Cycle
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/linked-list-cycle/
// Solved on: 2026-12-15T07:04:11.226Z

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        lst=[]
        slow=head
        while(slow!=None):
            lst.append(slow)
            slow=slow.next
            if slow in lst:
                return True     
        return False
                

        