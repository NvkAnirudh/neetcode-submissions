class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        hashmap = {i:[] for i in range(numCourses)}
        for course, preReq in prerequisites:
            hashmap[course].append(preReq)
        
        visit = set()

        def dfs(course):
            # detectting cycles
            if course in visit:
                return False
            # No pre reqs required
            if hashmap[course] == []:
                return True
            visit.add(course)
            for preReq in hashmap[course]:
                if not dfs(preReq): return False
            visit.remove(course)
            hashmap[course] = []
            return True
        
        for course in range(numCourses):
            if not dfs(course): return False
        
        return True