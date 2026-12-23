class Solution:
    def checkSubstring(self, open_count: int, s: str) -> bool:
        n = len(s)
        i = 0
        print(f"Starting open_count={open_count}, {s}")
        while i < n:
            if s[i] == '*':
                if open_count < 50:
                    if self.checkSubstring(open_count + 1, s[i+1:]) or self.checkSubstring(open_count, s[i+1:]):
                        return True
                    if open_count:
                        return self.checkSubstring(open_count - 1, s[i+1:])
                elif open_count < 70:
                    return self.checkSubstring(open_count, s[i+1:]) or self.checkSubstring(open_count - 1, s[i+1:]) or self.checkSubstring(open_count + 1, s[i+1:])
                else:
                    return self.checkSubstring(open_count - 1, s[i+1:]) or self.checkSubstring(open_count, s[i+1:]) or self.checkSubstring(open_count + 1, s[i+1:])
            if s[i] == '(':
                open_count += 1
            else:   # )
                if open_count > 0:
                    open_count -= 1
                else:
                    return False
            i += 1
        return open_count == 0

    def checkValidString(self, s: str) -> bool:
        return self.checkSubstring(0, s)
