class Solution:
    def countDays(self, days: int, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda x:x[0])
        free_days = 0
        latest_end = 0 
        for start , end in meetings:
            if start>latest_end +1:
                free_days += start - latest_end - 1

            if end> latest_end:
                latest_end = end
            
        if latest_end < days:
            free_days += days - latest_end
        
        return free_days

