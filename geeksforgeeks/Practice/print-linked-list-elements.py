// Problem: Linked List Traversal
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/print-linked-list-elements/1?source=explore
// Solved on: 2026-12-16T15:04:36.156Z

'''
class Node:
    def __init__(self, x: int) -> None:
        self.data = x
        self.next = None
'''

class Solution:
    def printList(self, head: 'Node') -> list[int]:
        # code here
        if head==None:
            return None
        temp=head
        
        while temp!=None:
            print(temp.data,end=" ")
            temp=temp.next
        return head