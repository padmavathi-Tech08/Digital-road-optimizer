import heapq

class Dijkstra:

    def shortest_path(self, graph, start, end):

        distances = {}
        previous = {}

        for node in graph.graph:

            distances[node] = float("inf")
            previous[node] = None

        distances[start] = 0

        pq = [(0, start)]

        while pq:

            current_distance, current_node = heapq.heappop(pq)

            if current_distance > distances[current_node]:
                continue

            if current_node == end:
                break

            for road in graph.neighbors(current_node):

                if road["closed"]:
                    continue

                neighbour = road["to"]

                weight = road["distance"] * road["traffic"]

                new_distance = current_distance + weight

                if new_distance < distances[neighbour]:

                    distances[neighbour] = new_distance

                    previous[neighbour] = current_node

                    heapq.heappush(
                        pq,
                        (new_distance, neighbour)
                    )

        path = []

        current = end

        while current is not None:

            path.append(current)

            current = previous[current]

        path.reverse()

        return path, distances[end]