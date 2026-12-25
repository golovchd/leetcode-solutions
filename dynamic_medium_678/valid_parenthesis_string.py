class Solution:
    def checkSubstring(self, open_count: int, s: str, open_budget: int, close_budget: int) -> bool:
        if open_count == 0 and open_budget == 0 and close_budget == 0:
            return True # only *, no openings before
        n = len(s)
        i = 0
        print(f"Starting open_count={open_count}, open_budget={open_budget}, close_budget={close_budget}, {s}")
        while i < n:
            if s[i] == '*':
                if open_count + open_budget < close_budget:
                    if self.checkSubstring(open_count + 1, s[i+1:], open_budget, close_budget) or self.checkSubstring(open_count, s[i+1:], open_budget, close_budget):
                        return True
                    if open_count:
                        return self.checkSubstring(open_count - 1, s[i+1:], open_budget, close_budget)
                elif open_count + open_budget == close_budget:
                    if self.checkSubstring(open_count, s[i+1:], open_budget, close_budget):
                        return True
                    if open_count > 0 and self.checkSubstring(open_count - 1, s[i+1:], open_budget, close_budget):
                        return True
                    return self.checkSubstring(open_count + 1, s[i+1:], open_budget, close_budget)
                else:
                    if open_count > 0 and self.checkSubstring(open_count - 1, s[i+1:], open_budget, close_budget):
                        return True
                    return self.checkSubstring(open_count, s[i+1:], open_budget, close_budget) or self.checkSubstring(open_count + 1, s[i+1:], open_budget, close_budget)
            if s[i] == '(':
                open_budget -= 1
                open_count += 1
            else:   # )
                close_budget -= 1
                if open_count > 0:
                    open_count -= 1
                else:
                    return False
            i += 1
        return open_count == 0

    def checkValidString(self, s: str) -> bool:
        open_budget = 0
        close_budget = 0
        first_non_star = -1
        last_non_star = -1
        len(s)
        for i in range(len(s)):
            if s[i] == '(':
                open_budget += 1
                if first_non_star == -1:
                    first_non_star = i
                last_non_star = i
            elif s[i] == ')':
                close_budget += 1
                if first_non_star == -1:
                    first_non_star  = i
                last_non_star = i
        if open_budget == 0 and close_budget == 0:
            print(f"{s} is True")
            return True
        if 2 * first_non_star - last_non_star - 1 > 0:
            res = self.checkSubstring(0, s[2 * first_non_star - last_non_star - 1:], open_budget, close_budget)
        else:
            res = self.checkSubstring(0, s, open_budget, close_budget)
        print(f"{s} is {res}")
        return res
