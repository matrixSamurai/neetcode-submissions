class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for s in strs:
            result += str(len(s)) + "#" + s
        
        return result

    def decode(self, s: str) -> List[str]:

        result = []
        i = 0

        while i < len(s):

            delIndex = s.index("#", i)

            strLen = int(s[i:delIndex])

            result.append(s[delIndex + 1 : delIndex + 1 + strLen])
            i = delIndex + 1 + strLen
        
        return result











