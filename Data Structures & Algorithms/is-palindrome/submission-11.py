class Solution:
    def isPalindrome(self, s: str) -> bool:
        # print('s', s)
        s = s.replace(' ', '').lower()
        # print(s)
        i = 0
        j = len(s) - 1
        while i < j:
            # ignore puncationation
            if s[i] == '?' or s[i] == "'" or s[i] == ',' or s[i] == '.' or s[i] == ':' or s[i] == '!' or s[i] == ']':
                i += 1
                continue
            if s[j] == '?' or s[j] == "'" or s[j] == ',' or s[j] == '.' or s[j] == ':' or s[j] == '!' or s[j] == ']':
                j -= 1
                continue
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True