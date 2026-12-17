class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        pref, suff = [2] * n, [2] * n
        pref[0] = suff[-1] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]: pref[i] = pref[i - 1] + 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]: suff[i] = suff[i + 1] + 1
        best = max(suff[1] + 1, pref[n - 2] + 1)
        for i in range(1, n - 1):
            best = max(best, pref[i - 1] + 1, suff[i + 1] + 1)
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 == 0:
                step, total = gap // 2, 3
                if i > 1 and nums[i - 1] - nums[i - 2] == step: total += pref[i - 1] - 1
                if i < n - 2 and nums[i + 2] - nums[i + 1] == step: total += suff[i + 1] - 1
                best = max(best, total)
        return best
