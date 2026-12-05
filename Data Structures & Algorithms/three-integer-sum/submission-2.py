class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)

        matches = set()

        # Given O(n^2) is constraint, just do two-sum on each variable
        for idx, n in enumerate(sorted_nums):
            # Exclude relevant obs
            if idx < len(sorted_nums):
                subset = sorted_nums[:idx] + sorted_nums[idx+1:]
            else:
                subset = sorted_nums[:idx]

            if len(subset) == 1:
                continue

            low = 0
            high = len(subset) - 1

            while low != high:
                new_sum = subset[low] + subset[high] + n
                if new_sum == 0:
                    if n < subset[low]:
                        new_pair = (n, subset[low], subset[high])
                    elif n < subset[high]:
                        new_pair = (subset[low], n, subset[high])
                    else:
                        new_pair = (subset[low], subset[high], n)
                    matches.add(new_pair)
                    low+=1

                elif new_sum < 0:
                    low += 1
                else:
                    high -= 1

        return [list(v) for v in matches] 






        