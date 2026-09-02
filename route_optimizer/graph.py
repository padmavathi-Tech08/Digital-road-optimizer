class Graph:

    def __init__(self):
        self.graph = {}

    def add_junction(self, junction):
        if junction not in self.graph:
            self.graph[junction] = []

    def add_road(self, source, destination, distance):

        self.add_junction(source)
        self.add_junction(destination)

        self.graph[source].append(
            {
                "to": destination,
                "distance": distance,
                "traffic": 1.0,
                "closed": False
            }
        )

        self.graph[destination].append(
            {
                "to": source,
                "distance": distance,
                "traffic": 1.0,
                "closed": False
            }
        )

    def neighbors(self, node):
        return self.graph[node]

    def display(self):

        print("\n========== CITY MAP ==========\n")

        for node in self.graph:

            print(node)

            for road in self.graph[node]:

                print(
                    f"   --> {road['to']} | "
                    f"{road['distance']} km | "
                    f"Traffic:{road['traffic']} | "
                    f"Closed:{road['closed']}"
                )