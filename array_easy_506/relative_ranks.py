class Solution:
    def getRank(self, score: int) -> str:
        top_ranks = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        s = 0
        e = self.n - 1
        index = (s + e) // 2
        while s < e - 1:
            if self.sorted[index] == score:
                break
            if self.sorted[index] < score:
                e = index
            else:
                s = index
            index = (s + e) // 2

        if self.sorted[index] != score:
            if self.sorted[s] == score:
                index = s
            else:
                index = e
        if index < 3:
            return top_ranks[index]
        return str(index + 1)

    def findRelativeRanks(self, score: list[int]) -> list[str]:
        self.n = len(score)
        self.sorted = sorted(score, reverse=True)
        return [ self.getRank(athlet_score) for athlet_score in score]
