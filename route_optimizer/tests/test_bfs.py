import unittest

from graph import Graph

from bfs import BFS


class TestBFS(unittest.TestCase):

    def setUp(self):

        self.city = Graph()

        self.city.add_road(

            "A",

            "B",

            1

        )

        self.city.add_road(

            "B",

            "C",

            1

        )

        self.city.add_road(

            "C",

            "D",

            1

        )

    def test_bfs(self):

        bfs = BFS()

        path = bfs.shortest_hops(

            self.city,

            "A",

            "D"

        )

        self.assertEqual(

            path,

            [

                "A",

                "B",

                "C",

                "D"

            ]

        )


if __name__ == "__main__":

    unittest.main()