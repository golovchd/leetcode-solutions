class Solution:
    def countNK(slef, k: int, n: int) -> int:
        # n! / (k!*(n-k)!)
        r = 1
        for i in range(k + 1, n + 1):
            r *= i
        for i in range(2, n - k +1):
            r //= i
        return r

    def climbStairs(self, n: int) -> int:
        max_2_count = n // 2
        r = 1   # All 1 steps
        for k in range(1, max_2_count + 1):
            r += self.countNK(k, n - k)
        return r
