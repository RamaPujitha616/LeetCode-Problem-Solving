// Problem: Longest Subsequence With Prime Differences I
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-subsequence-with-prime-differences-i/
// Solved on: 2026-12-13T03:11:52.199Z


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        prime = [True] * n
        prime[0] = prime[1] = False

        for i in range(2, int(n**0.5) + 1):
            if prime[i]:
                for j in range(i*i, n, i):
                    prime[j] = False

        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if prime[i-j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
