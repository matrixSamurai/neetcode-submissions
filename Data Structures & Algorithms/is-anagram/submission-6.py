class Solution:
    def isAnagramSorting(self, s: str, t: str) -> bool:

        return True if sorted(s) == sorted(t) else False
    
    def isAnagram(self, s: str, t:str) -> bool:

        map = {}

        for char in s:
            map[char] = map.get(char,0) + 1
        
        for char in t:
            if char not in map:
                return False
            freq = map[char]
            if freq > 0:
                map[char] -= 1
                if freq == 1:
                    del map[char]
            else:
                return False
        
        return True if not map else False
            
        