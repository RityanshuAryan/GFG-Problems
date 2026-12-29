class Solution:

    def minSubsets(self, arr: list[int]) -> int:

        # Count the frequency of each element.
        freq = {}
        maxCount = 0

        for x in arr:
            freq[x] = freq.get(x, 0) + 1
            maxCount = max(maxCount, freq[x])

        return maxCount