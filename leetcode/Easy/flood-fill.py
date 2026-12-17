// Problem: Flood Fill
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/flood-fill/
// Solved on: 2026-12-17T05:41:43.971Z

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        oldcolor=image[sr][sc]
        if image[sr][sc]==color:
            return image
        def FloodFill(sr,sc):
            if sr<0 or sc<0 or sr>=len(image) or sc>=len(image[0]) or image[sr][sc]!=oldcolor:
                return
            image[sr][sc]=color
            FloodFill(sr-1,sc)
            FloodFill(sr+1,sc)
            FloodFill(sr,sc-1)
            FloodFill(sr,sc+1)
        FloodFill(sr,sc)
        return image

                
            

            



        