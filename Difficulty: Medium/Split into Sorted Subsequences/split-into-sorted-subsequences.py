class Solution:

    def minDecreasingSub(self, arr: list[int]) -> int:

        # Stores the last element of each decreasing subsequence
        st = []

        # Process the elements from left to right
        for x in arr:

            # Find the smallest ending element strictly greater than x
            i = bisect_right(st, x)

            # If such a subsequence exists, replace its old ending,
            # since x will become its new ending
            if i < len(st):
                st[i] = x

            # Otherwise, start a new subsequence ending with x
            else:
                st.append(x)

        # Each element in the list represents one subsequence
        return len(st)