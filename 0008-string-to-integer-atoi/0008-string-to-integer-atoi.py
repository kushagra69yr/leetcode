
class Solution(object):
    def myAtoi(self, s):
        i = 0
        n = len(s)
        sign = 1
        num = 0

        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        # 1. Ignore leading whitespaces
        while i < n and s[i] == ' ':
            i += 1

        # 2. Check sign
        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1

        # 3. Convert digits to integer
        while i < n and s[i].isdigit():
            digit = int(s[i])
            num = num * 10 + digit
            i += 1

        # 4. Apply sign
        num = num * sign

        # 5. Handle 32-bit integer overflow
        if num > INT_MAX:
            return INT_MAX

        if num < INT_MIN:
            return INT_MIN

        return num
