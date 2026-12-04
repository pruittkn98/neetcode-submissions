class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
            if n in counts.keys():
                counts[n] += 1
            else:
                counts[n] = 1

        counts_sorted = dict(sorted(counts.items(), key=lambda x: -x[1]))
        return list(counts_sorted.keys())[:k]