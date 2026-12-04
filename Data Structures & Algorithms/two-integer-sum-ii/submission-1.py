class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # Two pointer, since already sorted
        low = 0
        high = len(numbers) - 1

        # End if the same
        while low < high:
            sum_comp = numbers[low] + numbers[high]
            if sum_comp == target:
                return [low + 1, high + 1]
            elif sum_comp < target:
                low += 1
            else:
                high -= 1

        return


        