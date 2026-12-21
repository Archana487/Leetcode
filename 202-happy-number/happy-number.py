class Solution(object):
    def isHappy(self, n):
        s = set()

        while n != 1:
            if n in s:
                return False

            s.add(n)
            total = 0

            while n > 0:
                digit = n % 10
                total = total + digit ** 2
                n = n // 10

            n = total

        return True 