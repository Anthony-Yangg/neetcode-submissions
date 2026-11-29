class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        sorted_nums = sorted(nums)
        max_count = 1
        count = 1
        #print(sorted_nums)
        for i in range(1,len(nums)):
            if sorted_nums[i] - sorted_nums[i-1] == 1:
                count = count + 1
            elif sorted_nums[i] - sorted_nums[i-1] == 0:
                pass
            else:
                count = 1

            if count > max_count:
                max_count = count
        return max_count
