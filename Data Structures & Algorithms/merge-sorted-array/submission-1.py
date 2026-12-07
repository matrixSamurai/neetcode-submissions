class Solution:
    def mergeExtraSpace(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        ## Idea is to start filling the big arr from last

        result = [0] * (m + n)
        counter = 0
        i, j = 0,0

        while i < m and j < n:
            if nums1[i] < nums2[j]:
                result[counter] = nums1[i]
                i += 1
            else:
                result[counter] = nums2[j]
                j += 1
            
            counter += 1
        
        while i < m :
            result[counter] = nums1[i]
            i += 1
            counter += 1
        
        while j < n :
            result[counter] = nums2[j]
            j += 1
            counter += 1
        
        for index, num in enumerate(result):
            nums1[index] = num
    
    def merge(self, nums1:List[int], m:int, nums2:List[int], n:int) -> None:

        last =  m + n -1

        i = m -1
        j = n - 1

        while j >= 0:

            if i >= 0 and nums1[i] > nums2[j]:
                nums1[last] = nums1[i]
                i -= 1
            else:
                nums1[last] = nums2[j]
                j -= 1

            last -= 1

            

        



        