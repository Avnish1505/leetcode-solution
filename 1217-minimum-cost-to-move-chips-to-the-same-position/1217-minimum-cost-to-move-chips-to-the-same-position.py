class Solution:
    def minCostToMoveChips(self, position: List[int]) -> int:
        even_count = 0
        odd_count = 0
        
        for p in position:
            if p % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
                
        # Chote wale group ko bade group par shift karna sabse sasta hoga
        return min(even_count, odd_count)