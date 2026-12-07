class Solution:
    def plusOneClever(self, digits: List[int]) -> List[int]:


        for i in range(len(digits) - 1, -1, -1):

            if digits[i] < 9:
                digits[i] += 1
                return digits
            
            digits[i] = 0
        
        return [1] + digits
    
    def plusOne(self, digits: List[int]) -> List[int]:

        carry = 1

        for i in range(len(digits)-1, -1, -1):

            total = carry + digits[i]

            if total > 9:
                carry = 1
                digits[i] = total % 10
            else:
                digits[i] = total
                carry = 0

        return [1] + digits if carry else digits










        