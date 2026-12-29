class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        for num in nums:
            res[num] += 1
        lst = []
        for key in res.keys():
            lst.append([res[key], key])
        lst.sort(reverse=True)

        r = []
        for v in lst:
            if k <= 0:
                break
            k -= 1
            r.append(v[1])

        return r