class Solution:

    def largestPermutation(self, arr: list[int]) -> list[int]:
        dq = []

        # Traverse the array from left to right
        for x in arr:

            # Insert at the front if the deque is empty
            # or the current element is greater than or equal to the front
            if not dq or x >= dq[0]:
                dq.insert(0, x)

            # Otherwise, insert at the back
            else:
                dq.append(x)

        # Convert the deque into a list and return it
        return dq