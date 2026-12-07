class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        ## Can be done with the map in the O(n)/O(n) time and space

        freq = {}

        for i in range(len(nums)):

            freq[nums[i]]= freq.get(nums[i], 0) + 1
        
        for item, freq in freq.items():
            if freq > len(nums) // 2:
                return item
        
        return -1

        