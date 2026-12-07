class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        ## XOR says, that when 2 same number XOR's they become 0

        res = 0

        for num in nums:
            res = res^num
        
        return res
        