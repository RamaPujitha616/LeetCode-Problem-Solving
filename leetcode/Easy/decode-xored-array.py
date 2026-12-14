// Problem: Decode XORed Array
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/decode-xored-array/
// Solved on: 2026-12-14T16:09:51.213Z

class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        res=[]
        
        res.append(first)
        for i in range(len(encoded)):
            c=res[i] ^ encoded[i]
            res.append(c)
        return res
        