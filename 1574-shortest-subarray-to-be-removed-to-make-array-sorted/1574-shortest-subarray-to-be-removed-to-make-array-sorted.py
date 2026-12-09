from typing import List


class Solution:
    def findLengthOfShortestSubarray(self, arr: List[int]) -> int:
        n = len(arr)

        left = 0
        while left + 1 < n and arr[left] <= arr[left + 1]:
            left += 1
        if left == n - 1:
            return 0

        right = n - 1
        while right > 0 and arr[right - 1] <= arr[right]:
            right -= 1

        ans = min(n - left - 1, right)

        j = right
        for i in range(left + 1):
            while j < n and arr[i] > arr[j]:
                j += 1
            if j == n:
                break
            ans = min(ans, j - i - 1)

        return ans
