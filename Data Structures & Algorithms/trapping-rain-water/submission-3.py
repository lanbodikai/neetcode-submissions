class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        n = len(height)
        
        prefix = []
        suffix = []
        prefmax = -1
        sufmax = -1
        count = 0

        for i in height:
            prefmax = max(prefmax, i)
            prefix.append(prefmax)
        
        for j in range(n -1, -1, -1):
            sufmax = max(sufmax, height[j])
            suffix.append(sufmax)
        
        suffix.reverse()
        
        for k in range(n):
            count += (min(prefix[k], suffix[k]) - height[k])

        return count
