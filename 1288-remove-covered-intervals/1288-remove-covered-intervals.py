class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:(x[0], -x[1]))
        remaining = 0
        max_end = 0

        for start , end in intervals:
            if end > max_end:
                remaining += 1
                max_end = end
            
        return remaining
        # time complexity = O(n log n) due to sorting 
        # space complexity = O(1) using extra space 
        #  [[1,4],[3,6],[2,8]]
        # after sort = [[1,4],[2,8],[3,6]]
        # for now max_ end is = 8
        # and remaining is = 2 
        # let's suppose a =         1 ---------- 4 
        # and next intervals b is =.   2 -------------8  
        # and c                            3 -------6(it's totally covered)