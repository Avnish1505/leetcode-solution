class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        n = len(intervals)
        removed = 0 

        for i in range(n):
            a , b = intervals[i]

            for j in range(n):
                if i == j:
                    continue

                c , d = intervals[j]
                
                if c <= a and b <= d:
                    removed += 1
                    break
                
        return n - removed
