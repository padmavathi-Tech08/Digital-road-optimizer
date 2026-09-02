import unittest

from api import app


class TestAPI(unittest.TestCase):

    def setUp(self):

        self.client = app.test_client()

    def test_home(self):

        response = self.client.get("/")

        self.assertEqual(

            response.status_code,

            200

        )

    def test_graph(self):

        response = self.client.get("/graph")

        self.assertEqual(

            response.status_code,

            200

        )

    def test_shortest_path(self):

        response = self.client.get(

            "/shortest_path?source=College&destination=Shopping%20Mall"

        )

        self.assertEqual(

            response.status_code,

            200

        )


if __name__ == "__main__":

    unittest.main()