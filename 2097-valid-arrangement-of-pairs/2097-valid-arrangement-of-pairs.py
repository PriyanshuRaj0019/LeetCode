from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        degree = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]
        for node, diff in degree.items():
            if diff == 1:
                start = node
                break

        stack = [start]
        path = []
        while stack:
            while adj[stack[-1]]:
                stack.append(adj[stack[-1]].pop())
            path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]