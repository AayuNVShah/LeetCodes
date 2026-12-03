class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        from collections import deque, defaultdict
        # 1. Give each ungrouped item its own new group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # 2. Build both graphs
        item_adj = defaultdict(list); item_indeg = [0] * n
        group_adj = defaultdict(list); group_indeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_adj[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    group_adj[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        # 3. Kahn's algorithm, reused for both graphs
        def topo(nodes_count, adj, indeg):
            q = deque(v for v in range(nodes_count) if indeg[v] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == nodes_count else []  # [] means a cycle

        item_order = topo(n, item_adj, item_indeg)
        group_order = topo(m, group_adj, group_indeg)
        if not item_order or not group_order:
            return []

        # 4. Put items into their group's bucket, keeping the item order
        buckets = defaultdict(list)
        for item in item_order:
            buckets[group[item]].append(item)

        # 5. Lay out the buckets in group order
        result = []
        for g in group_order:
            result.extend(buckets[g])   # groups with no items add nothing
        return result