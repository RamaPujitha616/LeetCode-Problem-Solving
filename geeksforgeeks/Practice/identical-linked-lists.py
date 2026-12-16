// Problem: 🔥🔥🔥Easiest Code 3 lines C++🔥🔥🔥
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/identical-linked-lists/1?source=explore
// Solved on: 2026-12-16T15:02:13.169Z

'''
# Node Class    
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
'''

class Solution:
    def areIdentical(self, head1, head2):
        # Code here
        p1=head1
        p2=head2
        while p1!=None and p2!=None:
            if p1.data!=p2.data:
                return False
            p1=p1.next
            p2=p2.next
        if p1 or p2:
            return False
        return True