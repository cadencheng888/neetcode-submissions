from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        num_prereqs = [0] * numCourses

        for course, pre in prerequisites:
            adj[pre].append(course)
            num_prereqs[course] += 1
        print(adj, num_prereqs)
        completions = 0
        q = deque()
        for i in range(len(num_prereqs)):
            if num_prereqs[i] == 0:
                q.append(i)

        while q:
            curr = q.popleft()
            completions += 1
            for course in adj[curr]:
                num_prereqs[course] -= 1
                if num_prereqs[course] == 0:
                    q.append(course)
        return completions == numCourses
