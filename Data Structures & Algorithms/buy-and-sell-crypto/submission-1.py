class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        minPrice = prices[0]
        best = 0

        for i in range(1,len(prices)):

            if minPrice < prices[i]:
                best = max(best, prices[i] - minPrice)
            else:
                minPrice = prices[i]
        
        return best



        

       
            




        



        