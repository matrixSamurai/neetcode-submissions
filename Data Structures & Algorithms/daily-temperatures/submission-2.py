class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        ## Classic Monotonic Stack problem

        stack = []
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):

            while stack and stack[-1][0] < temperatures[i]:
                element, index = stack.pop()
                result[index] = i - index
            
            stack.append((temperatures[i], i))
        
        return result
        

        