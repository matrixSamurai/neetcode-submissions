class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # Using the 2 pointer solution here to solve
        # time complexity - O(n)

        l = 0
        r = len(numbers) - 1

        while l < r:

            currSum = numbers[l] + numbers[r]

            if currSum == target:
                return [l+1,r+1]
            elif target < currSum:
                r -= 1
            else:
                l += 1
        
        return []


       

        ## ANother solution can be to use the binary search to 
        ## to search the remaining sum for all the elements
        # The time complexity for this will - O(n * logn)
        

        ## Another bad solution can be O(n^2), using the two loops
        