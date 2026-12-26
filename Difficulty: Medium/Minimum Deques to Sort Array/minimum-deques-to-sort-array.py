class Solution:

    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)

        if n == 0:
            return 0

        # Store elements with their original indices
        v = [(arr[i], i) for i in range(n)]

        v.sort()

        count = 1
        increasing = False

        # Identify valid deque groups
        for i in range(1, n):
            if v[i][1] > v[i - 1][1]:
                increasing = True
            elif increasing:
                count += 1
                increasing = False

        return count