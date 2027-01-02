class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        n = len(heights)

        for i in range(n):
            current_height = heights[i]
            start = i

            while stack and stack[-1][1] > current_height:

                top = stack.pop()
                previous_height = top[1]
                previous_index = top[0]

                width = i - previous_index
                area = width * previous_height

                max_area = max(max_area, area)

                start = previous_index
            
            stack.append([start, current_height])

        for item in stack:
            index = item[0]
            height = item[1]

            width = n - index
            area = width * height

            max_area = max(max_area, area)

        return max_area

