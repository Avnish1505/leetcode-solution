class Solution:
    def findMirrorException(self, nums: List[int]) -> int:
        # O(1) lookup aur duplicates skip karne ke liye set banao
        num_set = set(nums)
        
        for num in num_set:
            # Digits reverse karo (int() automatically leading zeros hata dega)
            rev_num = int(str(num)[::-1])
            
            # Agar reversed number array mein nahi hai, toh yahi Mirror Exception hai
            if rev_num not in num_set:
                return num
                
        return -1