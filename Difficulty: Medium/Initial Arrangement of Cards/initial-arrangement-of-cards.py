class Solution:

    # Find the (rank + 1)-th available position using binary lifting.
    def kth(self, rank, n, LOG, bit):
        pos, rem = 0, rank + 1

        for b in range(LOG, -1, -1):
            np = pos + (1 << b)

            if np <= n and bit[np] < rem:
                pos = np
                rem -= bit[np]

        return pos + 1

    def rotation(self, n: int) -> list[int]:
        bit = [0] * (n + 1)
        ans = [0] * n

        # Initialize the Fenwick Tree with all positions available.
        for i in range(1, n + 1):
            bit[i] += 1
            j = i + (i & -i)
            if j <= n:
                bit[j] += bit[i]

        LOG = 1
        while (1 << LOG) <= n:
            LOG += 1

        s, cur = n, 0

        # Assign cards in the order in which they must be removed.
        for k in range(1, n + 1):

            # Find the position that reaches the front after k rotations.
            r = (cur + k) % s
            p = self.kth(r, n, LOG, bit)

            ans[p - 1] = k

            # Remove the assigned position from the Fenwick Tree.
            i = p
            while i <= n:
                bit[i] -= 1
                i += i & -i

            s -= 1

            # Update the rank of the new front card.
            if s > 0:
                cur = r % s

        return ans