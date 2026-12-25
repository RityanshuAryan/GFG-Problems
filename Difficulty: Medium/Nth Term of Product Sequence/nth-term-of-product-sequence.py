class Solution:

    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = int(1e9 + 7)
        k = len(arr)

        # Initialize deque with the first k terms
        dq = arr[:]

        # Count of remaining suffix products
        old = 0

        # Product of newly generated terms
        pre = 1

        for i in range(k, n + 1):

            # Rebuild suffix products when all old entries are removed
            if old == 0:
                for j in range(k - 2, -1, -1):
                    dq[j] = (dq[j] * dq[j + 1]) % MOD

                old = k
                pre = 1

            # Calculate the next term
            term = (dq[0] * pre) % MOD

            # Remove the oldest entry
            dq.pop(0)
            old -= 1

            # Insert the new term
            dq.append(term)

            # Update the product of newly generated terms
            pre = (pre * term) % MOD

        return dq[-1]