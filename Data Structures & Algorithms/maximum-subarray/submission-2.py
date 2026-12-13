class Solution:
    def maxSubArrayInEfficient(self, nums: List[int]) -> int:

        maxSum = nums[0]

        for i in range(len(nums)):
            currSum = 0
            for j in range(i, len(nums)):
                currSum += nums[j]
                maxSum = max(maxSum, currSum)
        
        return maxSum
    
    def maxSubArrayRecursionTLE(self, nums: List[int]) -> int:
        def dfs(i, flag):
            if i == len(nums) - 1:
                return max(0, nums[i]) if flag else nums[i]
            if flag:
                return max(0, nums[i] + dfs(i + 1, True))
            return max(dfs(i + 1, False), nums[i] + dfs(i + 1, True))
        return dfs(0, False)


    ## Kadane Algorithm is the best solution to this
    def maxSubArray(self, nums: List[int]) -> int:

        globalMax = nums[0]
        currMax = nums[0]

        for i in range(1, len(nums)):

            if currMax < 0:
                currMax = nums[i]
            else:
                currMax += nums[i]
            
            globalMax = max(globalMax, currMax)
        
        return globalMax

       



        