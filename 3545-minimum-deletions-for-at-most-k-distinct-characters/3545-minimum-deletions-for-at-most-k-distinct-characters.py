
class Solution:
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        if len(freq) <= k:
            return 0

        values = sorted(freq.values())

        return sum(values[:len(freq) - k])
