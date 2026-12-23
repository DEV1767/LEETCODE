class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        larg=nums[0]
        small=nums[0]
        best=nums[0]
        for i in range(1,len(nums)):
            v1=nums[i]
            v2=larg*nums[i]
            v3=small*nums[i]

            larg=max(v1,v2,v3)
            small=min(v1,v2,v3)
            best=max(best,larg)
        return best