class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #dcareate an adjacency list, start with all inf, start as 0
        #heapq,

        graph = {}

        for u, v, t in times:
            if u not in graph:
                graph[u] = [(v, t)]
            else:
                graph[u].append((v, t))
        
        dist = {i: float('inf') for i in range(1, n + 1)}
 
        dist[k] = 0

        pq = [(0, k)]

        while pq:
            d, u = heapq.heappop(pq)

            if d > dist[u]:
                continue
            
            for v, t in graph.get(u, []):
                new = d + t

                if new < dist[v]:
                    dist[v] = new
                    heapq.heappush(pq, (new, v))

        result = max(dist.values())
        return result if result != float('inf') else -1



        