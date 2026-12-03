class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        seen = set()
        longest = 0

        ## Add to the hashSet
        for i in range(len(nums)):
            seen.add(nums[i])
        
        ## Calculate the longest streak for possible starting sequences
        for item in seen:
            if (item - 1) not in seen:
                currL = 1
                while (item + 1) in seen:
                    item += 1
                    currL += 1
                    
                if currL > longest:
                    longest = currL
        
        return longest
                


        