class Solution:
    def countBits(self, n: int) -> List[int]:
        def count(s):
            count = 0
            for i in bin(s):
                if i == "1":
                    count += 1
        
            return count
        res = []
        for i in range(n + 1):
            res.append(count(i))

        return res

        