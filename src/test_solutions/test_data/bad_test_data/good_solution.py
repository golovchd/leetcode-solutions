class Solution:
    def isPalindrome(self, x: int) -> bool:
        xs = str(x)
        s = 0
        e = len(xs) -1
        while(s < e and xs[s] == xs[e]):
            s += 1
            e -= 1
        return s >= e
