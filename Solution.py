class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        if not x:
            return 0
        
        MAX_VAL = 2147483647
        MIN_VAL = 2147483648

        # 'extract' sign from x:
        nonnegative = x >= 0
        if not nonnegative:
            x = -1 * x

        # put reverse of x into a list
        digits = []
        while x:
            # get lowest digit from x
            digits.append(x % 10)

            # remove lowest digit from x
            x //= 10

        # add up digits and look for overflow
        tens = 10
        prev_sum = 0
        sum = digits[-1]
        for i in range(len(digits) - 2, -1, -1):
            prev_sum += tens / 10 * digits[i + 1]
            sum += tens * digits[i]
            tens *= 10
            if prev_sum > sum or (sum > MAX_VAL and nonnegative) or (sum > MIN_VAL and not nonnegative):
                return 0

        return sum if nonnegative else sum * -1


print(Solution().reverse(-2147483648))