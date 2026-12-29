class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if strs == []:
            return [[]]
        if strs == [""]:
            return [[""]]

        strs_dict = {}

        for s in strs:
            sorted_str = ''.join(sorted(s))
            if sorted_str in strs_dict:
                strs_dict[sorted_str].append(s)
            else:
                strs_dict[sorted_str] = [s]
        
        return list(strs_dict.values())