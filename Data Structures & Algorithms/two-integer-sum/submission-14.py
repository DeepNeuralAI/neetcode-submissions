class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_with_idx = [(num, i) for i, num in enumerate(nums)]
        nums_with_idx.sort()
        l = 0
        r = len(nums) - 1

        while l < r:
            candidate_sum = nums_with_idx[l][0] + nums_with_idx[r][0]
            if candidate_sum == target:
                ans = [nums_with_idx[l][1], nums_with_idx[r][1]]
                return sorted(ans)
            
            if candidate_sum < target:
                l += 1
            else:
                r -= 1
        
        return []
        