class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2:
            return []
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        # return []

        # i = 0
        # j = len(nums) - 1

        # # sort the list
        # sorted_nums = []
        # for idx in range(len(nums)):
        #     sorted_nums.append([nums[idx], idx])
        # sorted_nums.sort()

        # while i < j:
        #     if sorted_nums[i][0] + sorted_nums[j][0] > target:
        #         j -= 1
        #     elif sorted_nums[i][0] + sorted_nums[j][0] < target:
        #         i += 1
        #     else:
        #         # let the smaller index go first
        #         return [min(sorted_nums[i][1], sorted_nums[j][1]), max(sorted_nums[i][1], sorted_nums[j][1])]

        # sol 3: use dict
        nums_dict = {}
        for i in range(len(nums)):
            # add each value to the dict. key: index, val: value
            val = nums[i]
            needed = target - val
            if needed in nums_dict:
                return [nums_dict[needed], i]
            nums_dict[val] = i

        return []