class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        perimeter = 0
        
        for r in range(rows):
            for c in range(cols):
                # Agar current cell land (1) hai
                if grid[r][c] == 1:
                    # Har land cell ki 4 sides hoti hain
                    perimeter += 4
                    
                    # Agar upar wala neighbor bhi land hai, toh 2 shared sides minus karo
                    if r > 0 and grid[r - 1][c] == 1:
                        perimeter -= 2
                        
                    # Agar left wala neighbor bhi land hai, toh 2 shared sides minus karo
                    if c > 0 and grid[r][c - 1] == 1:
                        perimeter -= 2
                        
        return perimeter