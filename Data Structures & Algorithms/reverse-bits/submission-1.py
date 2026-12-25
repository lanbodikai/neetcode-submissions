class Solution:
    def reverseBits(self, n: int) -> int:
        binary = format(n, "032b")
        temp = binary[::-1]
        return int(temp, 2)