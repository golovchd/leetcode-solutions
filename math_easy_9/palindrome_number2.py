class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        if x < 10:
            return True
        digits: list[int] = []
        while x:
            digits.append(x % 10)
            x //= 10
        s = 0
        e = len(digits) -1
        while(s < e and digits[s] == digits[e]):
            s += 1
            e -= 1
        return s >= e
