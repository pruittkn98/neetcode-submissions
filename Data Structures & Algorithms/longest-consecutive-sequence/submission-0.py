class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1

        # Starting point
        longest_seq = 1
        current_seq = 1

        sorted_nums = sorted(nums)
        for i, n in enumerate(sorted_nums):
            if i == 0:
                continue
            
            prev_num = sorted_nums[i - 1]
            if (prev_num + 1) == n:
                current_seq += 1

            # Nothing happens if they're just dupes
            elif prev_num == n:
                current_seq += 0

            # Reset to 1 (i.e. current streak)
            else:
                current_seq = 1

            if current_seq > longest_seq:
                longest_seq = current_seq

        return longest_seq


        