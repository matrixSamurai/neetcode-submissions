class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        index = 0
        flag = True

        if len(strs) == 1:
            return strs[0]

        while flag:

            for i in range(1,len(strs)):
                if len(strs[i]) <= index or len(strs[0]) <= index or strs[i][index] != strs[0][index]:
                    flag = False
                    break

            index += 1
        
        if index > 0:
            return strs[0][:index-1]
        else:
            return ""
        



        