class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        # initialize accumulator with first value of nums
        accumulator = nums[0]

        # loop through every other value of nums
        for i in range(1, len(nums)):

            # XOR with accumulator
            accumulator ^= nums[i]

        # returns the only number that doesn't appear twice
        return accumulator