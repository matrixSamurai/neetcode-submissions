class Solution:
    def pivotIndexIneff(self, nums: List[int]) -> int:

        psum = [0] * len(nums)
        ssum = [0] * len(nums)
        
        for i in range(1, len(nums)):
            psum[i] = psum[i-1] + nums[i-1]

        
        for i in range(len(nums)-2, -1, -1):
            ssum[i] = ssum[i+1] + nums[i+1]
        
        for i in range(len(nums)):
            if psum[i] == ssum[i]:
                return i
        
        return -1
    
    def pivotIndex(self, nums: List[int]) -> int:

        total = sum(nums)
        leftSum  = 0

        for i in range(len(nums)):

            if leftSum == total - leftSum - nums[i]:
                return i
            
            leftSum += nums[i]
        
        return -1

            




        
        

        