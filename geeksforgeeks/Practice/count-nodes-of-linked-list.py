// Problem: Length of Linked List
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/count-nodes-of-linked-list/1?source=explore
// Solved on: 2026-12-16T14:51:27.758Z

#Structure of linked list Node
'''class Node:
    def __init__(self, data):
        self.data = data
        self.next = None'''

class Solution:
    def getCount(self, head):
        len=0
        if head==None:
            return 0
        temp=head
        while temp!=None:
            len+=1
            temp=temp.next
        return len
            
        