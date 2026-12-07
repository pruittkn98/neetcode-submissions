class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 0:
            return -1

        def binary_search(low, high):
            if (low == high):
                if nums[low] != target:
                    return -1
                else:
                    return low

            mid = (low + high) // 2

            if target == nums[mid]:
                return mid

            elif target < nums[mid]:
                return binary_search(low, mid)
            else:
                return binary_search(mid + 1, high)

        return binary_search(0, len(nums) - 1)
        