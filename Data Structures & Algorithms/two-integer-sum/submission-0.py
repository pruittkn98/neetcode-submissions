class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i, number in enumerate(nums):
            diff = target - number
            check = map.get(diff, None)
            if check is None:
                map[number] = i

            else:
                return [check, i]

        return