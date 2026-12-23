class Solution:
    def checkSubstring(self, b: int, e: int) -> bool:
        if b == e:
            return self.s[b] == '*'
        if b + 1 == e:
            return self.s[b:e + 1] in ['()', '(*', '*)']
        if b + 2 ==  e:
            return self.s[b:e + 1] in ['(*)', '(**', '**)']
        if self.s[b:b + 2] == '()':
            print('cut () from beginning')
            return self.checkSubstring(b + 2, e)
        if self.s[e - 1:e + 1] == '()':
            print('cut () from ending')
            return self.checkSubstring(b, e - 2)
        if self.s[b] in '(*' and self.s[e] in '*)' and self.checkSubstring(b + 1, e - 1):
            return True
        if self.s[b] == '*' and self.checkSubstring(b + 1, e):
            return True
        if self.s[e] == '*' and self.checkSubstring(b, e - 1):
            return True
        return False

    def checkValidString(self, s: str) -> bool:
        self.s = s
        return self.checkSubstring(0, len(s) - 1)
