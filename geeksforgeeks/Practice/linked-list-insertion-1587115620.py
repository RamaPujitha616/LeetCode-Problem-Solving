// Problem: Linked List End Insertion
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/linked-list-insertion-1587115620/1?source=explore
// Solved on: 2026-12-16T14:47:26.403Z


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Solution:
    def insertAtEnd(self, head, x):
        newnode=Node(x)
        if head==None:
            return newnode
        temp=head
        while temp.next!=None:
            temp=temp.next
        temp.next=newnode
        return head
        
            