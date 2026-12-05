class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
            ans = [0] * n
            diff = [0] * (n + 1)
            for first,last,seats in bookings:
                left = first - 1
                right = last - 1
                diff[left] += seats
                diff[right + 1] -= seats
            running=0
            for i in range(len(ans)):
                running=running+diff[i]
                ans[i]=running
            return ans
