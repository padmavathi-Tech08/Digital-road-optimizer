from collections import deque


class BFS:

    def shortest_hops(self, graph, start, end):

        queue = deque([start])

        visited = {start}

        previous = {}

        while queue:

            node = queue.popleft()

            if node == end:
                break

            for road in graph.neighbors(node):

                if road["closed"]:
                    continue

                neighbour = road["to"]

                if neighbour not in visited:

                    visited.add(neighbour)

                    previous[neighbour] = node

                    queue.append(neighbour)

        path = []

        current = end

        while current != start:

            path.append(current)

            current = previous[current]

        path.append(start)

        path.reverse()

        return path