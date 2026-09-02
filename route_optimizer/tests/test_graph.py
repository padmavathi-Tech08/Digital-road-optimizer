import unittest

from graph import Graph


class TestGraph(unittest.TestCase):

    def setUp(self):

        self.city = Graph()

        self.city.add_road(
            "College",
            "Bus Stand",
            4
        )

    def test_add_road(self):

        self.assertIn(
            "College",
            self.city.graph
        )

        self.assertIn(
            "Bus Stand",
            self.city.graph
        )

    def test_neighbors(self):

        roads = self.city.neighbors("College")

        self.assertEqual(
            roads[0]["to"],
            "Bus Stand"
        )


if __name__ == "__main__":

    unittest.main()