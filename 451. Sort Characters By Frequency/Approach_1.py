from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        freq = Counter(s)

        chars = sorted(freq.keys(), key=lambda c: freq[c], reverse=True)

        result = []

        for ch in chars:
            result.append(ch * freq[ch])

        return "".join(result)