// Problem: Is Linked List Length Even
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/linked-list-length-even-or-odd/1?source=explore
// Solved on: 2026-12-16T15:09:32.272Z

"""
structure of link list node
class Node:
    # Constructor to initialize the node object
    def __init__(self, data):
        self.data = data
        self.next = None
        
"""    
class Solution:
    
    def isEven(self, head):
        # Code here
        len=0
        if head==None:
            return 0
        temp=head
        while temp!=None:
            len+=1
            temp=temp.next
        if len%2==0:
            return True
        else:
            return False
            