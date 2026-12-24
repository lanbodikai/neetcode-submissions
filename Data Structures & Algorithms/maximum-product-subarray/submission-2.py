class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dp = len(nums) * [0]

        #bin 1, 2, at bin 2, its either bin 2 or bin 2 * bin 1
        #bin 3, max bin 2, bin 3

        curMax = curMin = result = nums[0]

        for i in nums[1:]:
            temp = curMax * i
            curMax = max(i, temp, curMin * i)
            curMin = min(i, temp, curMin * i)
        
            result = max(result, curMax)
    
        return result