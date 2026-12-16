// Problem: Search in Linked List
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/search-in-linked-list-1664434326/1?source=explore
// Solved on: 2026-12-16T15:06:47.828Z

'''Structure of Linked List Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

class Solution:
    def searchKey(self, head, key):
        if head==None:
            return None
        temp=head
        while temp!=None:
            if temp.data==key:
                return True
            temp=temp.next
        return False
        