import streamlit as st

from graph import Graph
from dijkstra import Dijkstra
from traffic import TrafficManager
from road_closure import RoadClosure
from visualization import Visualizer


# -----------------------------
# Build City
# -----------------------------

def build_city():

    city = Graph()

    city.add_road("College", "Bus Stand", 4)
    city.add_road("College", "Hospital", 2)
    city.add_road("Bus Stand", "Railway Station", 5)
    city.add_road("Hospital", "Shopping Mall", 3)
    city.add_road("Railway Station", "Shopping Mall", 6)

    return city


city = build_city()

solver = Dijkstra()

traffic = TrafficManager()

closure = RoadClosure()

visualizer = Visualizer()

# -----------------------------
# Streamlit
# -----------------------------

st.set_page_config(
    page_title="Smart City Traffic Optimizer",
    layout="wide"
)

st.title("🚦 Smart City Traffic Optimizer")

nodes = list(city.graph.keys())

source = st.selectbox(
    "Source",
    nodes
)

destination = st.selectbox(
    "Destination",
    nodes,
    index=len(nodes)-1
)

# -----------------------------
# Shortest Path
# -----------------------------

if st.button("Find Shortest Path"):

    path, distance = solver.shortest_path(
        city,
        source,
        destination
    )

    st.success("Shortest Path Found")

    st.write("### Route")

    st.write(" ➜ ".join(path))

    st.write(f"### Distance : {distance:.2f} km")

# -----------------------------
# Random Traffic
# -----------------------------

st.divider()

st.subheader("Traffic Simulation")

if st.button("Generate Random Traffic"):

    traffic.update_traffic(city)

    st.success("Traffic Updated")

# -----------------------------
# Heavy Traffic
# -----------------------------

road1 = st.selectbox(
    "Road Start",
    nodes,
    key=1
)

road2 = st.selectbox(
    "Road End",
    nodes,
    key=2
)

factor = st.slider(
    "Traffic Factor",
    1.0,
    5.0,
    2.5
)

if st.button("Apply Heavy Traffic"):

    traffic.heavy_traffic(
        city,
        road1,
        road2,
        factor
    )

    st.success("Heavy Traffic Applied")

# -----------------------------
# Road Closure
# -----------------------------

st.divider()

st.subheader("Road Closure")

close1 = st.selectbox(
    "Close From",
    nodes,
    key=3
)

close2 = st.selectbox(
    "Close To",
    nodes,
    key=4
)

if st.button("Close Road"):

    closure.close_road(
        city,
        close1,
        close2
    )

    st.warning("Road Closed")

if st.button("Open Road"):

    closure.open_road(
        city,
        close1,
        close2
    )

    st.success("Road Reopened")

# -----------------------------
# Display Graph
# -----------------------------

st.divider()

if st.button("Show Graph"):

    visualizer.draw(city)

# -----------------------------
# Road Details
# -----------------------------

st.divider()

st.subheader("Road Information")

for node in city.graph:

    st.write(f"### {node}")

    for road in city.graph[node]:

        st.write(
            {
                "Destination": road["to"],
                "Distance": road["distance"],
                "Traffic": road["traffic"],
                "Closed": road["closed"]
            }
        )