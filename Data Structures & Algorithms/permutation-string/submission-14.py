class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        n = len(s2)
        s1_chars = [0] * 26
        s2_chars = [0] * 26

        for c in s1:
            s1_chars[ord(c) - ord('a')] += 1

        l = 0 
        for r in range(n):
            if r - l + 1 > m:
                s2_chars[ord(s2[l]) - ord('a')] -= 1
                l += 1

            s2_chars[ord(s2[r]) - ord('a')] += 1

            if s1_chars == s2_chars:
                return True

        return False

        