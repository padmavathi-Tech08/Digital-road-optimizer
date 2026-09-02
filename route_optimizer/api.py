from flask import Flask
from flask import jsonify
from flask import request

from graph import Graph
from dijkstra import Dijkstra
from traffic import TrafficManager
from road_closure import RoadClosure

app = Flask(__name__)

city = Graph()

city.add_road("College", "Bus Stand", 4)
city.add_road("College", "Hospital", 2)
city.add_road("Bus Stand", "Railway Station", 5)
city.add_road("Hospital", "Shopping Mall", 3)
city.add_road("Railway Station", "Shopping Mall", 6)

traffic = TrafficManager()
closure = RoadClosure()
solver = Dijkstra()


@app.route("/")
def home():

    return jsonify({

        "Project": "Smart City Traffic Optimizer",

        "Version": "3.0",

        "Status": "Running"

    })


@app.route("/graph")
def graph():

    return jsonify(city.graph)


@app.route("/shortest_path")
def shortest_path():

    source = request.args.get("source")

    destination = request.args.get("destination")

    path, distance = solver.shortest_path(

        city,

        source,

        destination

    )

    return jsonify({

        "source": source,

        "destination": destination,

        "distance": distance,

        "path": path

    })


@app.route("/traffic/update")
def update_traffic():

    traffic.update_traffic(city)

    return jsonify({

        "message": "Traffic Updated"

    })


@app.route("/traffic/heavy")
def heavy():

    source = request.args.get("source")

    destination = request.args.get("destination")

    factor = float(

        request.args.get("factor")

    )

    traffic.heavy_traffic(

        city,

        source,

        destination,

        factor

    )

    return jsonify({

        "message": "Heavy Traffic Added"

    })


@app.route("/road/close")
def close():

    source = request.args.get("source")

    destination = request.args.get("destination")

    closure.close_road(

        city,

        source,

        destination

    )

    return jsonify({

        "message": "Road Closed"

    })


@app.route("/road/open")
def open_road():

    source = request.args.get("source")

    destination = request.args.get("destination")

    closure.open_road(

        city,

        source,

        destination

    )

    return jsonify({

        "message": "Road Opened"

    })


if __name__ == "__main__":

    app.run(

        debug=True,

        port=5000

    )