class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        hashmap = {i:[] for i in range(numCourses)}
        for course, preReqs in prerequisites:
            hashmap[course].append(preReqs)
        
        cycle, visit = set(), set()
        output = []

        def dfs(course):
            if course in cycle:
                return False
            if course in visit:
                return True
            
            cycle.add(course)
            for preReq in hashmap[course]:
                if not dfs(preReq): return False
            
            cycle.remove(course)
            visit.add(course)
            output.append(course)
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return []
        return output