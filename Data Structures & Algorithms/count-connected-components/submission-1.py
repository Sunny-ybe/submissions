class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        #track variables
        visited = set()
        completed=set()
        res = 0
        mapping = {}

        #graph mapping
        for i in range(n):
            mapping[i] = []

        for i,j in edges:
            mapping[i].append(j)
            mapping[j].append(i)

        #call dfs to check components just add them recursively to visited set
        #and skip if there, add all at the end
        def dfs(node) -> int:
            #add this node to visited
            visited.add(node)
            #cal dfs on all its neighbors
            for neighbors in mapping[node]:
                if neighbors not in visited:
                    dfs(neighbors)


        # node i will have all connected node in visited and if not then its a component
        for i in range(n):
            if i not in visited:
                dfs(i)
                res+=1
        return res
        
       

        