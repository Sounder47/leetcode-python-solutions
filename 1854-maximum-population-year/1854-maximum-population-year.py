class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        diff=[0]*101
        for birth,death in logs:
            diff[birth-1950]+=1
            diff[death-1950]-=1
        running=0
        max_pop=0
        year=1950
        for i in range(len(diff)):
            running+=diff[i]
            if running>max_pop:
                max_pop=running
                year=i+1950
        return year