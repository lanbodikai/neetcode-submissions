class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        def helper(n):
            if n == 1:
                return True

            if n in seen:
                return False

            seen.add(n)

            temp = 0
            for i in str(n):
                temp += int(i) ** 2

            return helper(temp)

        return helper(n)