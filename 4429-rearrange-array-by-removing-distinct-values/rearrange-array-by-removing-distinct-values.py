
class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        ans = []

        while len(ans) < len(nums):
            for num in sorted(freq.keys()):
                if freq[num] > 0:
                    ans.append(num)
                    freq[num] -= 1

        return ans
