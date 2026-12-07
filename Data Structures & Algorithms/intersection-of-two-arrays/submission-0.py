class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:

        ## HashSet, best case - O(n + m), space = O(n)

        seen = set()
        result = []

        for num in nums1:
            seen.add(num)
        
        for num in nums2:
            if num in seen:
                result.append(num)
                seen.remove(num)
        
        return result

        