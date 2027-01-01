class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zero_count = 0
        max_len = 0
        
        for right in range(len(nums)):
            # 1. Right pointer se window expand karo
            if nums[right] == 0:
                zero_count += 1
                
            # 2. Agar window mein k se zyada zeros ho jayein, toh left se shrink karo
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
                
            # 3. Current valid window ki length update karo
            max_len = max(max_len, right - left + 1)
            
        return max_len