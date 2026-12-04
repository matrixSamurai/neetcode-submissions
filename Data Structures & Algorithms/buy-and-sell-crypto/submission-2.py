class Solution:
    def maxProfitWithoutSliding(self, prices: List[int]) -> int:

        minPrice = prices[0]
        best = 0

        for i in range(1,len(prices)):

            if minPrice < prices[i]:
                best = max(best, prices[i] - minPrice)
            else:
                minPrice = prices[i]
        
        return best
    
    def maxProfit(self, prices: List[int]) -> int:

        l = 0
        r = 1
        best = 0

        while r < len(prices):

            if prices[r] <= prices[l]:
                l = r
            
            best = max(best, prices[r] - prices[l])
            r += 1
        
        return best




        

       
            




        



        