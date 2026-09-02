import time

from dijkstra import Dijkstra

from bfs import BFS


class Performance:

    def compare(self, graph, start, end):

        dijkstra = Dijkstra()

        bfs = BFS()

        t1 = time.perf_counter()

        dijkstra.shortest_path(

            graph,
            start,
            end

        )

        t2 = time.perf_counter()

        bfs.shortest_hops(

            graph,
            start,
            end

        )

        t3 = time.perf_counter()

        print("\n===== PERFORMANCE =====")

        print(

            "Dijkstra :", round((t2 - t1) * 1000, 3),

            "ms"

        )

        print(

            "BFS      :", round((t3 - t2) * 1000, 3),

            "ms"

        )