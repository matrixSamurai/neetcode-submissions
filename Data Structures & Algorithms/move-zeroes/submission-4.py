class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        slow = 0
        fast = 0

        while fast < len(nums) and slow <= fast:

            if nums[fast] == 0:
                fast += 1

            elif nums[slow] == 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1

            else:
                fast += 1
                slow += 1
                


            
            
            
        