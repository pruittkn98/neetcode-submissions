class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = {}
        for word in strs:
            # Order alphabetically
            alpha = ''.join(sorted(word))
            if alpha in results.keys():
                results[alpha].append(word)
            else:
                results[alpha] = [word]

        return list(results.values())
        