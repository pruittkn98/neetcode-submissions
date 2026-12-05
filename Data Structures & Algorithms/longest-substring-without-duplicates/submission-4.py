class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Edge case
        if len(s) <= 1:
            return len(s)

        left = 0
        longest = 0
        window = set()
        for right in range(len(s)):
            while (s[right] in window):
                window.remove(s[left])
                left += 1
            window.add(s[right])
            longest = max(right - left + 1, longest)
                
            

        return longest
        