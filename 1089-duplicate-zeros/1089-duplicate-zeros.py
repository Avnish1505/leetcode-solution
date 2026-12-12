class Solution:
    def duplicateZeros(self, arr: List[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        n = len(arr)
        i = 0  # Original index pointer
        j = 0  # Virtual shifted index pointer
        
        # Pass 1: Find the exact cutoff point where virtual length reaches n
        while j < n:
            if arr[i] == 0:
                j += 2
            else:
                j += 1
            i += 1
            
        # Pointers ko last valid position par wapas lao
        i -= 1
        j -= 1
        
        # Pass 2: Peeche se elements ko unki sahi jagah par copy karo
        while i >= 0:
            # Agar virtual index array boundary ke andar hai toh value likho
            if j < n:
                arr[j] = arr[i]
                
            # Agar element 0 hai, toh ek aur 0 duplicate karo
            if arr[i] == 0:
                j -= 1
                if j < n:
                    arr[j] = 0
                    
            i -= 1
            j -= 1