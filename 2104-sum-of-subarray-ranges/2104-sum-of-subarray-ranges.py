class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_subarray_max(arr: list[int]) -> int:
            n = len(arr)
            stack = []
            total = 0
            for right in range(n + 1):
                while stack and (right == n or arr[stack[-1]] <= arr[right]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    count = (mid - left) * (right - mid)
                    total += arr[mid] * count
                stack.append(right)
            return total
        return sum_subarray_max(nums) + sum_subarray_max([-x for x in nums])
