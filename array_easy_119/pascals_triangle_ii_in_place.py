class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        if rowIndex == 0:
            return [1]
        if rowIndex == 1:
            return [1, 1]
        ret = [1, 1]
        for i in range(1, rowIndex):
            prev = ret[0]
            for j in range(1, i + 1):
                save = ret[j]
                ret[j] = prev + ret[j]
                prev = save
            ret.append(1)
        return ret
