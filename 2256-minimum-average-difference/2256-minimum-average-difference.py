from typing import List


class Solution:

  def minimumAverageDifference(self, nums: List[int]) -> int:
    n = len(nums)
    ans = 0
    min_diff = float('inf')

    prefix_sum = 0
    suffix_sum = sum(nums)

    for i, num in enumerate(nums):
      prefix_sum += num
      suffix_sum -= num

      left_avg = prefix_sum // (i + 1)
      right_avg = 0 if i == n - 1 else suffix_sum // (n - i - 1)

      diff = abs(left_avg - right_avg)

      if diff < min_diff:
        min_diff = diff
        ans = i

    return ans
