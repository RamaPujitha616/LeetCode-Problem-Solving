import heapq
class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        d=sorted(intervals,key=lambda x:x[0])
        heap=[]
        heapq.heappush(heap,d[0][1])
        for i in range(1,len(d)):
            for k in heap:
                if k<d[i][0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap,d[i][1])
                    break
                else:
                    heapq.heappush(heap,d[i][1])
                    break
            
        return len(heap)
        