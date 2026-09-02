class RoadClosure:

    def close_road(self, graph, source, destination):

        for road in graph.graph[source]:

            if road["to"] == destination:

                road["closed"] = True

        for road in graph.graph[destination]:

            if road["to"] == source:

                road["closed"] = True

    def open_road(self, graph, source, destination):

        for road in graph.graph[source]:

            if road["to"] == destination:

                road["closed"] = False

        for road in graph.graph[destination]:

            if road["to"] == source:

                road["closed"] = False