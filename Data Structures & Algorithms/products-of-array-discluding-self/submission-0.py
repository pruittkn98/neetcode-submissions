class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return

        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        results = [1] * len(nums)

        for i, n in enumerate(nums):
            inverse_idx = len(nums)-i-1
            if i == 0:
                prefix[i] = n
                suffix[inverse_idx] = nums[inverse_idx]
            else:
                prefix[i] = prefix[i-1] * n
                suffix[inverse_idx] = suffix[inverse_idx+1] * nums[inverse_idx]

        for i in range(len(nums)):
            if i == 0:
                results[i] = suffix[i+1]
            elif i == (len(nums) - 1):
                results[i] = prefix[i-1]
            else:
                results[i] = prefix[i-1] * suffix[i+1]
        return results


        