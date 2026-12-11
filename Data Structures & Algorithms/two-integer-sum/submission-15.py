class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       # Use space instead of time
        num_to_idx = {}

        for i, num in enumerate(nums):
            remainder = target - num

            if remainder in num_to_idx:
                return [num_to_idx[remainder], i]
            
            num_to_idx[num] = i
        
        return []
            
            