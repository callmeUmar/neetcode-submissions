class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []
        combo = []

        def helper(i , combo):

            if sum(combo) == target:
                combinations.append(combo.copy())
                return

            if sum(combo) > target or i >= len(nums):
                return
            
            combo.append(nums[i])
            helper(i , combo)
            combo.pop()
            helper(i + 1, combo)
        
        helper(0 , combo)
        return combinations

                
        