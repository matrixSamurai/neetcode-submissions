class Solution:
    def majorityElementMap(self, nums: List[int]) -> int:

        ## Can be done with the map in the O(n)/O(n) time and space

        freq = {}

        for i in range(len(nums)):

            freq[nums[i]]= freq.get(nums[i], 0) + 1
        
        for item, freq in freq.items():
            if freq > len(nums) // 2:
                return item
        
        return -1
    
    def majorityElement(self, nums: List[int]) -> int:

        ## THe boyer-moore algorithm is here

        res = 0
        count = 0

        for num in nums:

            if count == 0:
                res = num
                count = 1
            elif num == res:
                count += 1
            else:
                count -= 1
        
        return res
            




        