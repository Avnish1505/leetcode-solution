class Solution:
    def oddCells(self, m: int, n: int, indices: List[List[int]]) -> int:
        # Track karo ki har row aur col odd baar increment hui hai ya even baar
        row_odd = [False] * m
        col_odd = [False] * n
        
        for r, c in indices:
            # Har baar +1 hone par Even -> Odd aur Odd -> Even ho jata hai
            row_odd[r] = not row_odd[r]
            col_odd[c] = not col_odd[c]
            
        # Odd aur Even rows/cols count karo
        r_odd = sum(row_odd)
        c_odd = sum(col_odd)
        r_even = m - r_odd
        c_even = n - c_odd
        
        # Odd + Even = Odd aur Even + Odd = Odd
        return (r_odd * c_even) + (r_even * c_odd)