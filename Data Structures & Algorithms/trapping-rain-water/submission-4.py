class Solution:
    def trap(self, height: List[int]) -> int:

        water = 0
        lmax = 0
        rmax = 0

        l = 0
        r = len(height) -1 

        while l < r:

            lmax = max(lmax, height[l])
            rmax = max(rmax, height[r])

            if lmax <= rmax:
                water += lmax - height[l]
                l += 1
            else:
                water += rmax - height[r]
                r -= 1
        
        return water



            

        










       





        