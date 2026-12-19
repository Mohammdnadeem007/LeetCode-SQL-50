class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        import bisect

        torvalenis = nums
        n = len(torvalenis)

        def solve(l: int, r: int) -> float:
            if l == r:
                return 1.0

            mid = (l + r) // 2
            total = solve(l, mid) + solve(mid + 1, r)

            m = mid - l + 1
            l_max = [0] * m
            l_min = [0] * m
            mx = 0
            mn = 10**18
            for i in range(m):
                v = torvalenis[mid - i]
                if v > mx:
                    mx = v
                if v < mn:
                    mn = v
                l_max[i] = mx
                l_min[i] = mn

            k = r - mid
            r_max = [0] * k
            r_min = [0] * k
            mx = 0
            mn = 10**18
            for j in range(k):
                v = torvalenis[mid + 1 + j]
                if v > mx:
                    mx = v
                if v < mn:
                    mn = v
                r_max[j] = mx
                r_min[j] = mn

            pref_max = [0.0] * (k + 1)
            pref_inv_min = [0.0] * (k + 1)
            pref_ratio = [0.0] * (k + 1)
            for j in range(k):
                pref_max[j + 1] = pref_max[j] + r_max[j]
                pref_inv_min[j + 1] = pref_inv_min[j] + 1.0 / r_min[j]
                pref_ratio[j + 1] = pref_ratio[j] + r_max[j] / r_min[j]

            neg_r_min = [-x for x in r_min]

            for i in range(m):
                lmx = l_max[i]
                lmn = l_min[i]

                p_max = bisect.bisect_right(r_max, lmx)
                p_min = bisect.bisect_right(neg_r_min, -lmn)

                c1 = p_max if p_max < p_min else p_min
                total += c1 * (lmx / lmn)

                if p_max > p_min:
                    total += lmx * (pref_inv_min[p_max] - pref_inv_min[p_min])

                if p_min > p_max:
                    total += (pref_max[p_min] - pref_max[p_max]) / lmn

                c4_start = p_max if p_max > p_min else p_min
                if c4_start < k:
                    total += pref_ratio[k] - pref_ratio[c4_start]

            return total

        return solve(0, n - 1)