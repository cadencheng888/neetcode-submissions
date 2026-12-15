from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        num_prereqs = [0] * numCourses

        for course, pre in prerequisites:
            adj[pre].append(course)
            num_prereqs[course] += 1
        q = deque()
        for i in range(numCourses):
            if num_prereqs[i] == 0:
                q.append(i)
        completed = 0
        
        while q:
            curr = q.popleft()
            completed += 1
            
            for course in adj[curr]:
                    num_prereqs[course] -= 1
                    if num_prereqs[course] == 0:
                        q.append(course)
            
        return completed == numCourses
            