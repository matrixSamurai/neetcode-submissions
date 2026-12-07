class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        news = s.rsplit()
        return len(news[len(news) - 1])
        