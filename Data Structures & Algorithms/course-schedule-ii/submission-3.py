from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        num_prereqs = [0] * numCourses
        for pre, course in prerequisites:
            adj[pre].append(course)
            num_prereqs[course] += 1
        q = deque()
        order = []
        completions = 0
        for i in range(numCourses):
            if num_prereqs[i] == 0:
                q.append(i)
        print("adj: ", adj)
        print("num prereqs: ", num_prereqs)
        print(q)
        while q:
            curr = q.popleft()
            completions += 1
            order.append(curr)
            for course in adj[curr]:
                num_prereqs[course] -= 1
                if num_prereqs[course] == 0:
                    q.append(course)
        order.reverse()
        if numCourses == completions:
            return order
        return []
