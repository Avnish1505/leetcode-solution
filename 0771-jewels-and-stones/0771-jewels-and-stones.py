class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        # O(1) lookup ke liye jewels ko set mein convert karo
        jewel_set = set(jewels)
        
        count = 0
        for stone in stones:
            if stone in jewel_set:
                count += 1
                
        return count