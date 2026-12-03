from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 1. Assign unique group IDs to ungrouped items (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        
        # 2. Build dependency graphs and in-degree arrays for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr_item in range(n):
            for prev_item in beforeItems[curr_item]:
                item_graph[prev_item].append(curr_item)
                item_indegree[curr_item] += 1
                
                # Add a group dependency only if the items belong to different groups
                if group[curr_item] != group[prev_item]:
                    group_graph[group[prev_item]].append(group[curr_item])
                    group_indegree[group[curr_item]] += 1
        
        # Helper function for Kahn's Topological Sort
        def topo_sort(graph: dict, indegree: List[int], total_nodes: int) -> List[int]:
            queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
            order = []
            
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
                        
            return order if len(order) == total_nodes else []
        
        # 3. Topologically sort both items and groups
        item_order = topo_sort(item_graph, item_indegree, n)
        group_order = topo_sort(group_graph, group_indegree, group_id)
        
        # If a cycle exists in either graph, no valid ordering is possible
        if not item_order or not group_order:
            return []
        
        # 4. Group the sorted items together while preserving their relative item order
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)
            
        # 5. Combine items in the order of sorted groups
        res = []
        for grp in group_order:
            res.extend(ordered_groups[grp])
            
        return res
