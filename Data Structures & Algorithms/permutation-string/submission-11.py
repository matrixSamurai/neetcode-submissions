class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        fixedMap = defaultdict(int)
        checkMap = defaultdict(int)

        if len(s2) < len(s1):
            return False

        for i in range(len(s1)):
            fixedMap[s1[i]] += 1
            checkMap[s2[i]] += 1

        if fixedMap == checkMap:
            return True 

        l = 0
        r = len(s1) -1

        while r < len(s2) -1 :

            checkMap[s2[l]] -= 1

            if checkMap[s2[l]] == 0:
                del checkMap[s2[l]]

            l += 1
            r += 1

            checkMap[s2[r]] += 1

            if fixedMap == checkMap:
                return True 

            print(fixedMap)
            print(checkMap)
            print("************************")
            
        
        return False





        