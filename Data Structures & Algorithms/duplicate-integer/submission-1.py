class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        lst = set()
        for x in nums:
            if x in lst:
                return True
            lst.add(x)
        return False