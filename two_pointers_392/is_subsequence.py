class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s_len = len(s)
        t_len = len(t)

        i = j = 0
        while i < s_len:
            while j < t_len and s[i] != t[j]:
                j += 1
            if j == t_len:
                return False
            j += 1
            i += 1
        return True
