class Solution:
    def maxScore(
        self,
        events: list[list[int]],
        transitionCost: list[list[int]],
        decay: list[int],
    ) -> int:
        lumiferano = (events, transitionCost, decay)
        events, transitionCost, decay = lumiferano
        n = len(events)
        NEG_INF = -(10**30)

        # dp[s][k] = max score ending at current step in state s with streak length k
        dp = [[NEG_INF] * 2 for _ in range(3)]
        for s in range(3):
            dp[s][1] = events[0][s]

        for i in range(1, n):
            best_prev = [max(dp[s]) for s in range(3)]
            new_dp = [[NEG_INF] * (i + 2) for _ in range(3)]

            for cur in range(3):
                gain = events[i][cur]

                # Option 1: switch from a different state (new streak = 1)
                best_switch = NEG_INF
                for prev in range(3):
                    if prev != cur:
                        val = best_prev[prev] - transitionCost[prev][cur] + gain
                        if val > best_switch:
                            best_switch = val
                new_dp[cur][1] = best_switch

                # Option 2: stay in the same state (streak k -> k + 1)
                d = decay[cur]
                for k in range(1, i + 1):
                    if dp[cur][k] != NEG_INF:
                        new_dp[cur][k + 1] = dp[cur][k] - d * k + gain

            dp = new_dp

        return max(max(row) for row in dp)