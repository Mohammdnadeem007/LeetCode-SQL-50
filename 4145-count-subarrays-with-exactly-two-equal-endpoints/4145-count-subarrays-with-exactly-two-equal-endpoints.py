class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        velnoratis = nums
        seen = set()
        ans = 0

        for x in velnoratis:
            if x in seen:
                ans += 1
            else:
                seen.add(x)

        return ans