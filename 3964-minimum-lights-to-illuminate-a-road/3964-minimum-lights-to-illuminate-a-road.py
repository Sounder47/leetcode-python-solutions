class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1
        lit_count = 0
        dark_streak = 0
        ans = 0
        for d in diff:
            lit_count += d
            if lit_count == 0:
                dark_streak += 1
            else:
                ans += (dark_streak + 2) // 3
                dark_streak = 0
        ans += (dark_streak + 2) // 3
        return ans
