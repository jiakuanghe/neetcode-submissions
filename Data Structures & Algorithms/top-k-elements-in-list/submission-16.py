class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count the frequency for each num
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        
        # convert the frequency to the array. use index as the frequency
        freq_arr = [[] for _ in range(len(nums) + 1)]

        for key in count:
            value = count[key]
            freq_arr[value] += [key]

        result = []
        for i in range(len(freq_arr) - 1, 0, -1):
            if k <= 0:
                break
            # check if it's empty on this bucket
            if freq_arr[i] != []:
                k -= len(freq_arr[i])
                result.extend(freq_arr[i])
        return result