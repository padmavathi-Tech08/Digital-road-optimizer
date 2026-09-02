from graph import Graph
from dijkstra import Dijkstra
from bfs import BFS
from utils import title


def build_city():

    city = Graph()

    city.add_road("College", "Bus Stand", 4)
    city.add_road("College", "Hospital", 2)
    city.add_road("Bus Stand", "Railway Station", 5)
    city.add_road("Hospital", "Shopping Mall", 3)
    city.add_road("Railway Station", "Shopping Mall", 6)

    return city


def main():

    city = build_city()

    title("SMART CITY TRAFFIC OPTIMIZER")

    city.display()

    dijkstra = Dijkstra()

    path, distance = dijkstra.shortest_path(
        city,
        "College",
        "Shopping Mall"
    )

    print("\nShortest Path")

    print(" -> ".join(path))

    print(f"\nDistance : {distance:.2f} km")

    bfs = BFS()

    print("\nBFS Path")

    print(
        " -> ".join(
            bfs.shortest_hops(
                city,
                "College",
                "Shopping Mall"
            )
        )
    )


if __name__ == "__main__":
    main()