class Solution:

    def decodeArray(self, presum: list[int]) -> list[int]:
        n = len(presum)

        # Traverse from right to left
        for i in range(n - 1, 0, -1):

            # Reconstruct each element using consecutive prefix sums
            presum[i] = presum[i] - presum[i - 1]

        # Return the reconstructed array
        return presum