from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # prereqs = [1, 0], [1, 2], [0, 1], numCourses = 3
        # adj = [1], [0], [1]
        # prereq_amount = [2, 0, 0]
        # course = 1, pre = 0
        # course = 1, pre = 2
        # course = 0, pre = 1
        # q = 2
        # curr = 2, q = 1
        # curr = 1

        adj = [[] * numCourses for _ in range(numCourses)]
        prereq_amount = [0] * numCourses

        for course, pre in prerequisites:
            adj[pre].append(course)
            prereq_amount[course] += 1
        q = deque()
        coursesFinished = 0
        for i, amount in enumerate(prereq_amount):
            if amount == 0:
                q.append(i)
                coursesFinished += 1

        while q:
            curr = q.popleft()
            for course in adj[curr]:
                prereq_amount[course] -= 1
                if prereq_amount[course] == 0:
                    coursesFinished += 1
                    q.append(course)
        return coursesFinished == numCourses
