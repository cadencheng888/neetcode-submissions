class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        num_prereqs = [0] * numCourses
        for course, pre in prerequisites:
            adj[pre].append(course)
            num_prereqs[course] += 1
        
        q = deque()

        for i in range(numCourses):
            if num_prereqs[i] == 0:
                q.append(i)
        order = []

        while q:
            curr = q.popleft()
            order.append(curr)
            for course in adj[curr]:
                num_prereqs[course] -= 1
                if num_prereqs[course] == 0:
                    q.append(course)
        if len(order) == numCourses:
            return order
        return []
            
        