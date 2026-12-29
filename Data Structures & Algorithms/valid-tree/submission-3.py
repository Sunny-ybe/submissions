class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #not a valid tree if cycle, if a pair is in visited then cycle

        visited = set()
       
        mapping = {}
        
        #mapping the graph tree
        for i in range(n):
            mapping[i] = []

        for i,j in edges:
            mapping[i].append(j)
            mapping[j].append(i)

        def dfs(node, parent):
            # if node in visited and not node != parent:
            #     return False no need actually
            
            #now process this node and its neighbors and detect cycle
            visited.add(node)
            for neighbors in mapping[node]:
                if neighbors == parent:
                    continue
                else:
                    if neighbors in visited:
                        return False
                    if not dfs(neighbors,node):
                        return False
            return True

       
        return dfs(0,-1) and len(visited)==n




        