class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        hashmap = {}
        dep_count = numCourses * [0]
        queue = deque()
        res = []

        for a, b in prerequisites:
            if b not in hashmap:
                hashmap[b] = []
            hashmap[b].append(a)
            dep_count[a] += 1
        
        for course in range(numCourses):
            if dep_count[course] == 0:
                queue.append(course)

        while queue:
            course = queue.popleft()
            res.append(course)

            for depend in hashmap.get(course, []):
                dep_count[depend] -= 1
                if dep_count[depend] == 0:
                    queue.append(depend)
        
        if len(res) != numCourses:
            return []
        
        return res