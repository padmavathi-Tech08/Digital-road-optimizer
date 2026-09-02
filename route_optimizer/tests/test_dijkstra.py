import unittest

from graph import Graph

from dijkstra import Dijkstra


class TestDijkstra(unittest.TestCase):

    def setUp(self):

        self.city = Graph()

        self.city.add_road(
            "College",
            "Bus Stand",
            4
        )

        self.city.add_road(
            "College",
            "Hospital",
            2
        )

        self.city.add_road(
            "Hospital",
            "Shopping Mall",
            3
        )

        self.city.add_road(
            "Bus Stand",
            "Shopping Mall",
            10
        )

    def test_shortest_path(self):

        solver = Dijkstra()

        path, distance = solver.shortest_path(

            self.city,

            "College",

            "Shopping Mall"

        )

        self.assertEqual(

            distance,

            5

        )

        self.assertEqual(

            path,

            [

                "College",

                "Hospital",

                "Shopping Mall"

            ]

        )


if __name__ == "__main__":

    unittest.main()