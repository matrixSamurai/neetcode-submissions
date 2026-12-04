class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l = 0
        r = 0
        seen = set()
        longest = 0

        while l <= r and r < len(s):

            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            seen.add(s[r])
            r += 1

            longest = max(len(seen), longest)
        

        return longest



        