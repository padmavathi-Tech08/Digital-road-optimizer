import json

from graph import Graph


class JSONLoader:

    def load(self, filename):

        city = Graph()

        with open(filename, "r") as file:

            data = json.load(file)

        for road in data["roads"]:

            city.add_road(

                road["source"],
                road["destination"],
                road["distance"]

            )

        return city