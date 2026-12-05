class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
            diff = [0] * 1001
            for person,start,stop in trips:
                diff[start]+=person
                diff[stop]-=person
            running = 0
            for num in diff:
                running += num
                if running > capacity:
                    return False
            return True