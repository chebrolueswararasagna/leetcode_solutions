
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        s = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                extra = 0 if j == 0 else k * (c[n] - c[j])

                dp[i] = min(
                    dp[i],
                    dp[j] + s[i] * (c[i] - c[j]) + extra
                )

        return dp[n] + k * c[n]
