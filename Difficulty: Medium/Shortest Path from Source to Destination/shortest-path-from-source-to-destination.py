import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        src -= 1
        dest -= 1

        def dijkstra(start):
            dist = [float('inf')] * n
            dist[start] = 0
            pq = [(0, start)]

            while pq:
                d, u = heapq.heappop(pq)

                if d != dist[u]:
                    continue

                for v, w in adj[u]:
                    v -= 1
                    nd = d + w

                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            return dist
        dist_src = dijkstra(src)
        if dist_src[dest] == float('inf'):
            return [-1]
        dist_dest = dijkstra(dest)
        ans = [src + 1]
        u = src
        while u != dest:
            candidates = []
            for v, w in adj[u]:
                v -= 1

                if (dist_src[u] + w + dist_dest[v] ==
                        dist_src[dest]):
                    candidates.append(v)

            if not candidates:
                return [-1]
            u = min(candidates)
            ans.append(u + 1)
        return ans