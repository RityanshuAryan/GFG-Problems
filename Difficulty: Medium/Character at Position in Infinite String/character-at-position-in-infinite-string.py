class Solution:

    def posInfinite(self, s: str, pos: int) -> str:
        n = len(s)

        length = n
        step = 1

        # Find the construction level containing pos.
        while length < pos:
            length = 2 * length + step
            step += 1

        # Work backwards through the levels.
        while step > 1:
            prevLen = (length - (step - 1)) // 2

            # Position lies in the newly inserted '$' characters.
            if pos > prevLen and pos <= prevLen + step - 1:
                return '$'

            if pos <= prevLen:
                # Position belongs to the previous string.
                length = prevLen
            else:
                # Position belongs to reverse(previous string).
                pos = length - pos + 1
                length = prevLen

            step -= 1

        # Position is inside the original string.
        return s[pos - 1]