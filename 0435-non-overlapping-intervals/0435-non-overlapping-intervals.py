class Solution:
    def eraseOverlapIntervals(self, a: list[list[int]]) -> int:
        d=sorted(a,key=lambda x:x[1])
        print(d)
        p=d[0][1]
        res=[]
        c=1
        for i in range(1,len(d)):
            if p<=d[i][0]:
                p=d[i][1]
                c+=1
            else:
                res.append(d[i])
        return len(res)
        
       
        