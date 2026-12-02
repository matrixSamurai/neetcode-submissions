class Solution:
    def groupAnagramsHashKey(self, strs: List[str]) -> List[List[str]]:
        ## O(m * n log n)
        ## Create the hashkey as the sorted keys of the str

        map = {}

        for s in strs:
            key = "".join(sorted(s))
            if key in map:
                map[key].append(s)
            else:
                lst = []
                lst.append(s)
                map[key] = lst
        
        return list(map.values())
    

    def groupAnagrams(self, strs: list[str]) -> List[List[str]]:

        # o(m * n) - m is number of strings, and n is len of longest str
        ## The mutable such as the list or array cannot be used as the key
        # to the map, use the tuple instead, it's efficient than sorting

        map = {}

        for s in strs:

            table = [0] * 26

            for char in s:
                table[ord(char) - ord("a")] += 1
            
            if tuple(table) in map:
                map[tuple(table)].append(s)
            else:
                lst = []
                lst.append(s)
                map[tuple(table)] = lst
        
        return list(map.values())
            




        