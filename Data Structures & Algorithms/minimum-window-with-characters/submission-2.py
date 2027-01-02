class Solution:
    def minWindow(self, s: str, t: str) -> str:
        start = 0
        end = 0
        n = len(s)
        min_res = float('inf')
        res = ""

        seen = {}
        count = {}

        for i in t:
            seen[i] = seen.get(i, 0) + 1

            have = 0
            need = len(seen)
        
        for end in range(len(s)):
            curr = s[end]
            count[curr] = count.get(curr, 0) + 1

            if curr in seen and count[curr] == seen[curr]:
                have += 1

            while have == need:
                if end - start + 1 < min_res:
                    min_res = end - start + 1
                    res = s[start:end + 1]


                left = s[start]
                count[left] -= 1

                if left in seen and count[left] < seen[left]:
                    have -= 1

                start += 1                    
        return res