class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        k_max = 0
        k = 0
        i = j = s = 0
        s_len = len(sequence)
        w_len = len(word)
        while i < s_len:
            if sequence[i] != word[j]:  # Looking for a word start
                i = s + 1
                s = i
                k = 0
                print(f"Not match, i={i}, j={j}, s={s}, k={k}, k_max={k_max}")
                continue
            print(f"Starting next work check from i, i={i}, j={j}, s={s}, k={k}, k_max={k_max}")
            # iterate over word while matching
            while i < s_len and j < w_len and sequence[i] == word[j]:
                i += 1
                j += 1
            # check if word is fully matched
            if j == w_len and i <= s_len and sequence[i - 1] == word[j - 1]:
                k += 1
                if k > k_max:
                    k_max = k
                s = i - w_len   # saved start of last word in sequence
                print(f"Word ended, i={i}, j={j}, s={s}, k={k}, k_max={k_max}")
            else:   # Prepare for a next word search
                if i == s_len:  # Exit checks if reached end of sequence on mismatch
                    break
                i = s + 1
                s = i
                k = 0
                print(f"Word mismatched, i={i}, j={j}, s={s}, k={k}, k_max={k_max}")
            j = 0

        return k_max
