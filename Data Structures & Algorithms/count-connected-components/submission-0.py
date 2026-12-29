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

         #call dfs to check components
        def dfs(node) -> int:
            visited.add(node)
            for neighbors in mapping[node]:
                if neighbors not in visited:
                    dfs(neighbors)


        for i in range(n):
            if i not in visited:
                dfs(i)
                res+=1
        return res
        
       

        