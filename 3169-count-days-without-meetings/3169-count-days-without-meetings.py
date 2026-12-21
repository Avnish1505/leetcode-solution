class Solution:
    def countDays(self, days: int, meetings: list[list[int]]) -> int:
        # Step 1: Meetings ko start day ke hisaab se sort karo
        meetings.sort(key=lambda x: x[0])
        
        free_days = 0
        latest_end = 0  # Ab tak kisi meeting ne last kaunsa din cover kiya hai
        
        # Step 2: Har meeting par loop chalao
        for start, end in meetings:
            
            # Agar current meeting pichhli meeting khatam hone ke 1 din baad bhi shuru na ho
            # Toh beech mein free days ka gap hai
            if start > latest_end + 1:
                free_days += start - latest_end - 1
            
            # Overlap handle karne ke liye max use kar rahe hain
            # Jaise [1, 10] ke baad agar [2, 5] aaye, toh latest_end 10 hi rehna chahiye
            if end > latest_end:
                latest_end = end
                
        # Step 3: Aakhiri meeting ke baad agar kuch din bache hain toh unhe add karo
        if latest_end < days:
            free_days += days - latest_end
            
        return free_days