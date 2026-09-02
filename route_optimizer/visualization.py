import networkx as nx # pyright: ignore[reportMissingModuleSource]

import matplotlib.pyplot as plt


class Visualizer:

    def draw(self, graph):

        G = nx.Graph()

        for node in graph.graph:

            for road in graph.graph[node]:

                G.add_edge(

                    node,

                    road["to"],

                    weight=road["distance"]

                )

        pos = nx.spring_layout(G)

        nx.draw(

            G,

            pos,

            with_labels=True,

            node_size=2000,

            font_size=10

        )

        labels = nx.get_edge_attributes(

            G,

            "weight"

        )

        nx.draw_networkx_edge_labels(

            G,

            pos,

            edge_labels=labels

        )

        plt.title(

            "Smart City Road Network"

        )

        plt.show()