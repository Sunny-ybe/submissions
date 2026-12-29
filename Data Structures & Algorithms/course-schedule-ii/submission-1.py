
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
       
        #all vars to track courses
        res = []
        visiting = set()
        completed = set()
        course_map = {}

        #create a course map
        for i in range(numCourses):
            course_map[i] = []

        #create a adj list of courses
        for course, prereq in prerequisites:
            course_map[course].append(prereq)









        #create the dfs
        def dfs(course_num):
            #cycle detection
            if course_num in visiting:
                return False
            if course_num in completed:
                return True
          
            #track visiting
            visiting.add(course_num)
            
            #dfs on all the prereqs
            if not course_map[course_num]:
                completed.add(course_num)
            
            for prereqs in course_map[course_num]:
                if not dfs(prereqs):
                    return False

            completed.add(course_num)

            res.append(course_num)
            visiting.remove(course_num)
           
            return True            











        #check for each course and return
        for c in course_map:
            if not dfs(c):
                return []
        return res
        
        
            
        

        

        
        