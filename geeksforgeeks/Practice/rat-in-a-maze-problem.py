// Problem: Rat in Maze
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/rat-in-a-maze-problem/1
// Solved on: 2026-12-18T05:55:40.822Z

class Solution:
    def ratInMaze(self, maze: list[list[int]]) -> list[str]:
        n=len(maze)
        ans=[]
        output=""
        def fun(i,j,output):
            if i<0 or j<0 or i>=n or j>=n or maze[i][j]==0:
                return 
            if i==n-1 and j==n-1:
                ans.append(output)
                return
            maze[i][j]=0
            output+='D'
            fun(i+1,j,output)
            output=output[:-1]
            
            output+='L'
            fun(i,j-1,output)
            output=output[:-1]
            
            output+='R'
            fun(i,j+1,output)
            output=output[:-1]                                                    

            output+='U'
            fun(i-1,j,output)
            output=output[:-1]
            
            maze[i][j]=1
        if n>0 and maze[0][0]==1:
            fun(0,0,output)
        return ans