class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        result = set()

        for i in range(len(nums) - 2):

            l = i + 1
            r = len(nums) - 1

            target = - 1 * nums[i]

            while l < r:

                currSum = nums[l] + nums[r]

                if currSum == target:
                    triplet = (nums[i], nums[l], nums[r])
                    if triplet not in result:
                        result.add(triplet)
                    l +=1
                    r -= 1
                elif currSum > target:
                    r -= 1
                else:
                    l += 1
        
        return list(list(triplet) for triplet in result)





        
        