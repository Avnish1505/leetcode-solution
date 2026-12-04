class Solution:
    def partitionDisjoint(self, nums: List[int]) -> int:
        # Shuru mein maante hain ki left mein sirf pehla element nums[0] hai
        left_max = nums[0]
        curr_max = nums[0]
        partition_idx = 0
        
        for i in range(1, len(nums)):
            # Overall maximum update karte raho
            curr_max = max(curr_max, nums[i])
            
            # Agar current element left_max se chota hai, toh ise left mein lena hi padega
            if nums[i] < left_max:
                partition_idx = i
                # Left expand ho gaya toh ab tak ka overall max hi naya left_max banega
                left_max = curr_max
                
        # Index 0-based hai isliye length ke liye +1
        return partition_idx + 1