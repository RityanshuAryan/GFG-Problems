class Solution:

    def longestEqualK(self, arr: list[int], k: int) -> int:
        n = len(arr)
        left = 0
        maxLength = 0
        sum = 0

        dq = []

        for right in range(n):
            sum += arr[right]

            # Maintain monotonic decreasing deque
            while dq and dq[-1] < arr[right]:
                dq.pop()
            dq.append(arr[right])

            # Shrink window if required increments exceed k
            while 1 * dq[0] * (right - left + 1) - sum > k:
                sum -= arr[left]

                if arr[left] == dq[0]:
                    dq.pop(0)
                left += 1

            # Update maximum subarray length
            maxLength = max(maxLength, right - left + 1)

        return maxLength