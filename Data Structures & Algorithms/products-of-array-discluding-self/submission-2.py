class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix = [1] * len(nums)
        prefix[0] = 1

        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
        
        suffixProduct = 1
        for i in range(len(nums)-1, -1, -1):
            temp = nums[i]
            nums[i] = suffixProduct * prefix[i]
            suffixProduct *= temp

        return nums
    
    # def productExceptSelf(self, nums: List[int]) -> List[int]:



        