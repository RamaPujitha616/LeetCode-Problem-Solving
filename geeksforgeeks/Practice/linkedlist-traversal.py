// Problem: Print Linked List
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/linkedlist-traversal/1?source=explore
// Solved on: 2026-12-16T15:10:04.661Z

"""
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
"""

class Solution:
    def printList(self, head):
        # code here
        if head==None:
            return None
        temp=head

        while temp!=None:
            print(temp.data,end=" ")
            temp=temp.next
        return head