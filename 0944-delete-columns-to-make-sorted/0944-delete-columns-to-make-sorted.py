class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        rows = len(strs)
        cols = len(strs[0])
        delete_count = 0
        
        # Har column ko top-to-bottom check karo
        for col in range(cols):
            for row in range(1, rows):
                # Agar upar wala character niche wale se bada hai, toh sorted nahi hai
                if strs[row - 1][col] > strs[row][col]:
                    delete_count += 1
                    break  # Is column ka faisla ho gaya, agle column par jao
                    
        return delete_count