class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        
        # 1. 1 se n tak ka ideal sum
        expected_sum = n * (n + 1) // 2
        
        # 2. Array ka actual sum aur unique elements ka sum
        actual_sum = sum(nums)
        unique_sum = sum(set(nums))
        
        # 3. Formula apply karo
        duplicate = actual_sum - unique_sum
        missing = expected_sum - unique_sum
        
        return [duplicate, missing]