class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        if rowIndex == 0:
            return [1]
        if rowIndex == 1:
            return [1, 1]
        prev = self.getRow(rowIndex - 1)
        ret: list[int] = [1]
        for i in range(len(prev) - 1):
            ret.append(prev[i] + prev[i+1])
        ret.append(1)
        return ret
