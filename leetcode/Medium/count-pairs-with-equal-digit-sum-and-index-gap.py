// Problem: Count Pairs With Equal Digit Sum and Index Gap
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/count-pairs-with-equal-digit-sum-and-index-gap/
// Solved on: 2026-12-13T03:13:50.539Z


class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        velunorika = nums[:]
        freq = {}
        ans = 0

        for j, num in enumerate(velunorika):
            if j >= d:
                x = velunorika[j-d]
                s = sum(map(int, str(x)))
                freq[s] = freq.get(s, 0) + 1

            s = sum(map(int, str(num)))
            ans += freq.get(s, 0)

        return ans

        