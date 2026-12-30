class Solution:

    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:

        # Check if construction is possible
        if n > 2 * (r - l) + 1:
            return [-1]

        # Maximize the decreasing part
        dec = min(n - 2, r - l)

        # Calculate the increasing part
        inc = n - 1 - dec

        res = []

        # Insert increasing elements including the peak
        for i in range(r - inc, r + 1):
            res.append(i)

        # Insert decreasing elements
        for i in range(1, dec + 1):
            res.append(r - i)

        return res