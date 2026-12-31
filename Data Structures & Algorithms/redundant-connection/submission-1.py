from collections import defaultdict
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        #below is intuitive but non optimal solution
        # #create an adj list
        # mapping = defaultdict(list)
        # #check if i can reach V from U
        # def dfs(u,v,visited:set):
        #     if u==v:
        #         return True
        #     visited.add(u)
        #     #dfs on all neighbors
        #     for neighbors in mapping[u]:
        #         #skip all the visited ones
        #         if neighbors not in visited:
        #             #re use the dfs return value
        #             if dfs(neighbors,v,visited):
        #                 return True
        #     return False
       
        # for u,v in edges:
        #     #create visited set every single exploration
        #     visited = set()
        #     #if dfs says v can be reached from u means cyclic
        #     if dfs(u,v,visited):
        #         return [u,v]
        #     else:
        #         mapping[u].append(v)
        #         mapping[v].append(u)

        # Using Union Find 

        #track parent of all the nodes
        par = [i for i in range(len(edges)+1)]
        #how big of a component they are
        rank = [1]*(len(edges)+1)

        def find_parent(n):
            if n !=par[n]:
                par[n]= find_parent(par[n])
            return par[n]
            

        #returns true if n1 and n2 are not connected
        def union(n1,n2):
            p1, p2 = find_parent(n1), find_parent(n2)
            if p1==p2:
                return False
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1]+= rank[p2]
            else:
                par[p1] = p2 
                rank[p2]+= rank[p1]
            
            return True

        for n1,n2 in edges:
            if not union(n1,n2):
                return [n1,n2]

                

                




        