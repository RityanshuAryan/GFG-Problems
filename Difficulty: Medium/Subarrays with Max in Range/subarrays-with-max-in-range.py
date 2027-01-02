class Solution:

    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        n = len(arr)
        count = 0
        lastInvalid = -1
        lastValid = -1

        # Traverse the array once
        for i in range(n):

            # If arr[i] is out of range,
            # reset lastValid
            if arr[i] > r:
                lastInvalid = i
                lastValid = -1

            # If arr[i] is within range,
            # update lastValid
            if arr[i] >= l and arr[i] <= r:
                lastValid = i

            # Add valid subarrays ending at index i
            if lastValid != -1:
                count += lastValid - lastInvalid

        return count