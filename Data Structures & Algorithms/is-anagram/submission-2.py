class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dic = {}
        t_dic = {}

        for x in s:
            if x in s_dic:
                s_dic[x] += 1
            else:
                s_dic[x] = 1
        
        for x in t:
            if x in t_dic:
                t_dic[x] += 1
            else:
                t_dic[x] = 1
        
        # for key in s_dic.keys():
        #     if s_dic.get(key) != t_dic.get(key):
        #         return False

        # return True

        return s_dic == t_dic