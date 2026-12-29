class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            k = [0] * 26
            # iterate each character in s, and update its frequency for each character
            for c in s:
                k[ord(c) - ord('a')] += 1
            # make k as a key for each str
            res[tuple(k)].append(s)
        
        return list(res.values())