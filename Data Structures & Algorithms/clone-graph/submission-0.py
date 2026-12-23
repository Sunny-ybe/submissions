"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}

        def clone_dfs(node):
            if node in oldToNew:
                return oldToNew[node]
            
            deep_copy = Node(node.val)
            oldToNew[node] = deep_copy

            for n in node.neighbors:
                deep_copy.neighbors.append(clone_dfs(n))

            return deep_copy
        return clone_dfs(node) if node else None
            
                

        
        