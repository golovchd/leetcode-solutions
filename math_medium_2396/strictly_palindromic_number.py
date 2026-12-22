class Solution:
    def ifNbaseBPalindromic(self, n: int, b: int) -> bool:
        r = ""
        c = 0
        while n:
            l = n % b
            r += str(l)
            n = n // b
            c += 1
        for i in range(0, c // 2):
            if r[i] != r[c - 1 - i]:
                return False
        return True

    def isStrictlyPalindromic(self, n: int) -> bool:
        for b in range(2, n - 1):
            if not self.ifNbaseBPalindromic(n, b):
                return False
        return True
