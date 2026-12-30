class Solution:

    def encode(self, strs: List[str]) -> str:
        # we can count how many characters for each item
        # ["a", "bc"] -> 1#a2#bc
        # ["a, "bc]
        count = []
        for s in strs:
            count.append(str(len(s)))
            count.append('#')
            count.append(s)
        return "".join(count)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = s.find('#', i) # the index of # starts at the index i
            length = int(s[i:j])
            result.append(s[j+1:j+length + 1])
            i = j + length + 1

        return result