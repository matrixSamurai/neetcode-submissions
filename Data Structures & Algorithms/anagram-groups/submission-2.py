class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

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
        