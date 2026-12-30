import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        masks = np.arange(size, dtype=np.int32)

        cnt = np.zeros(size, dtype=np.int8)
        for i in range(n):
            cnt[1 << i : 1 << (i + 1)] = cnt[: 1 << i] + 1

        dp = np.full(size, -1, dtype=np.int32)
        dp[0] = 0

        for k in range(n):
            layer = masks[(cnt == k) & (dp >= 0)]
            for v in range(n):
                bit = 1 << v
                m = layer[((layer & bit) == 0) & ((layer & pre[v]) == pre[v])]
                nm = m | bit
                dp[nm] = np.maximum(dp[nm], dp[m] + score[v] * (k + 1))

        return int(dp[-1])