class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # for course in col 1 i need to finish col 2
        # [0,1]
        # [1,2]
        # [0,3]
        # [a,b]
        # impossible if there's a cycle 
        # iterate the list using DFS and make a dependency graph of courses
        # a cycle is detected if the same course [a,b] is already in the tracker set
        if not prerequisites:
            return True

        visiting = set()
        completed = set()

        #build a mapping of all courses

        #STEP 1: I need a list for all courses
        course_map = {}
        for i in range(numCourses):
            course_map[i] = []
        
        #STEP 2: create adjacency list for teh courses
        for course, prereq in prerequisites:
            course_map[course].append(prereq)

        #STEP 3 A:  create a DFS and return boolean
        def dfs(course_number):
            if course_number in visiting:
                return False
            if course_number in completed:
                return True
            visiting.add(course_number)
            if not course_map[course_number]:
                visiting.remove(course_number)
                return True
            else:
                for prereq in course_map[course_number]:
                    if not dfs(prereq):
                        return False
            visiting.remove(course_number)
            completed.add(course_number)
                    
            return True

        for c in course_map:
            if not dfs(c):
                return False
        return True
          


        #STEP 3 B: iterate through the adj list and call dfs 
        # for c1,c2 in prerequisites:
        #     if c1 not in completed or c2 not in completed:
        #         return False
        #     return True
            
        
        

        
            
             
            













        
        