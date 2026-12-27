class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = set()
        pq = [(0, 0)]
        count = 0

        while len(visited) < n:
            cost, u = heapq.heappop(pq)

            if u in visited:
                continue

            visited.add(u)
            count += cost

            x1, y1 = points[u]

            for v in range(n):
                if v not in visited:
                    x2, y2 = points[v]

                    new = abs(x2 - x1) + abs(y2 - y1)

                    heapq.heappush(pq, (new, v))
        
        return count
