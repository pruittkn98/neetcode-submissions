import numpy as np
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # check length equivalence
        if len(s) != len(t):
            return False

        if sorted(s) == sorted(t):
            return True

        return False
        