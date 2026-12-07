class Solution:

    def isHappy(self, n: int) -> bool:

        seen = set()

        while True:
            square = self.sumOfSquare(n)

            if square == 1:
                return True

            if square in seen:
                return False
            else:
                seen.add(square)
                n = square


    def sumOfSquare(self, n: int) -> int:

        totalSum = 0

        while n:
            digit = n% 10
            totalSum += digit * digit
            n = n // 10
        
        return totalSum
        