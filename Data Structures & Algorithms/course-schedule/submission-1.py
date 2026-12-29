class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # for course in col 1 i need to finish col 2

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
        
        #STEP 2: create adjacency list for the courses
        for course, prereq in prerequisites:
            course_map[course].append(prereq)

        #STEP 3 A:  create a DFS and return boolean
        def dfs(course_number):
            if course_number in visiting:
                return False
            if course_number in completed:
                return True

            # start checking the course number
            visiting.add(course_number)
            #if no prereq then return True
            if not course_map[course_number]:
                visiting.remove(course_number)
                return True
            else:
                #dfs on all the prereqs
                for prereq in course_map[course_number]:
                    #if dfs says False then return
                    if not dfs(prereq):
                        return False
            #remove the course_number as it has been visited and add it to completed
            visiting.remove(course_number)
            completed.add(course_number)
                
            #default true as all went well
            return True


        #check for all the courses and call dfs, if all good then return True
        for c in course_map:
            if not dfs(c):
                return False
        return True
          
        
        

        
            
             
            













        
        