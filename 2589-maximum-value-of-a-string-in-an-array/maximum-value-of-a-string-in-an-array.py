
class Solution:
    def maximumValue(self, strs):
        maximum = 0

        for s in strs:
            if s.isdigit():
                value = int(s)
            else:
                value = len(s)

            maximum = max(maximum, value)

        return maximum
