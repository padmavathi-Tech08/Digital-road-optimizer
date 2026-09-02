import random


class TrafficManager:

    def update_traffic(self, graph):

        for node in graph.graph:

            for road in graph.graph[node]:

                road["traffic"] = round(random.uniform(1.0, 3.0), 2)

    def heavy_traffic(self, graph, source, destination, factor):

        for road in graph.graph[source]:

            if road["to"] == destination:

                road["traffic"] = factor

        for road in graph.graph[destination]:

            if road["to"] == source:

                road["traffic"] = factor

    def reset(self, graph):

        for node in graph.graph:

            for road in graph.graph[node]:

                road["traffic"] = 1.0