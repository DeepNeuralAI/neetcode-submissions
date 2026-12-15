class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0:
            return False

        num_to_idx = {}

        for i, num in enumerate(nums):
            if num in num_to_idx and abs(num_to_idx[num] - i) <= k:
                return True
            
            num_to_idx[num] = i
        
        return False
        