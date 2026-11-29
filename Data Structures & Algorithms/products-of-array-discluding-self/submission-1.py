class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1]*len(nums)
        suf = [1]*len(nums)
        k = len(nums)
        prefix = 1
        suffix = 1
        res = []
        for i in range(len(nums)):
            pref[i] = prefix
            prefix = prefix * nums[i]

        for i in range(len(nums)):
            suf[k - 1 - i] = suffix
            suffix = suffix * nums[k - 1 - i]
        for i in range(k):
            res.append(int(pref[i]*suf[i]))
        return res