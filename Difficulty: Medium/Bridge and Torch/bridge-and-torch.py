class Solution:

    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)

        if n == 1:
            return times[0]
        if n == 2:
            return times[1]
        if n == 3:
            return times[0] + times[1] + times[2]

        # Variables to store the minimum crossing
        # times for the last two calculations
        prev2 = times[1]
        prev1 = times[0] + times[1] + times[2]
        curr = -1

        # Calculate minimum crossing time iteratively
        for i in range(4, n + 1):

            # Case 1: Send two fastest people
            # first and the fastest one returns
            option1 = times[1] + times[0] \
                             + times[i - 1] + times[1]

            # Case 2: Send two slowest people first
            # and the second fastest returns
            option2 = times[i - 1] + times[0] \
                             + times[i - 2] + times[0]

            # Calculate the minimum crossing
            # time for i people
            curr = min(prev2 + option1, prev2 + option2)

            # Update the values for the
            # next iteration
            prev2 = prev1
            prev1 = curr

        return curr