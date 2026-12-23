class Solution:
    def maxSubArray(self, nums):
        current = nums[0]   # best sum ending here
        best = nums[0]      # best sum found anywhere

        for i in range(1, len(nums)):
            current = max(nums[i], current + nums[i])
            best = max(best, current)

        return best


        