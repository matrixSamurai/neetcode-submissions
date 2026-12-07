class Solution:
    def lengthOfLastWordUsingFunc(self, s: str) -> int:

        news = s.rsplit()
        return len(news[len(news) - 1])
    
    def lengthOfLastWord(self, s: str) -> int:

        flag = False
        ans = 0

        for i in range(len(s) - 1, -1, -1):
            if s[i] == " " and not flag:
                continue
            elif s[i] == " " and flag:
                return ans
            else:
                ans+= 1
                flag = True
        
        return ans


        