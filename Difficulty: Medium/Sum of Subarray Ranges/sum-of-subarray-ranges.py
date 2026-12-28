class Solution:

    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        leftMin = [0] * n
        rightMin = [0] * n
        leftMax = [0] * n
        rightMax = [0] * n

        st = []

        # Previous smaller or equal element
        for i in range(n):
            while st and arr[st[-1]] > arr[i]:
                st.pop()

            leftMin[i] = i + 1 if not st else i - st[-1]
            st.append(i)

        st.clear()

        # Next strictly smaller element
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            rightMin[i] = n - i if not st else st[-1] - i
            st.append(i)

        st.clear()

        # Previous greater or equal element
        for i in range(n):
            while st and arr[st[-1]] < arr[i]:
                st.pop()

            leftMax[i] = i + 1 if not st else i - st[-1]
            st.append(i)

        st.clear()

        # Next strictly greater element
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] <= arr[i]:
                st.pop()

            rightMax[i] = n - i if not st else st[-1] - i
            st.append(i)

        # Calculate total contribution
        totalSum = 0

        for i in range(n):
            maxContri = leftMax[i] * rightMax[i] * arr[i]
            minContri = leftMin[i] * rightMin[i] * arr[i]

            totalSum += (maxContri - minContri)

        return totalSum