import os
import json
import networkx as nx
from networkx.readwrite import json_graph

OUTPUT_DIR = "outputs"
GRAPH_DIR = "graph_store"

os.makedirs(GRAPH_DIR, exist_ok=True)

def build_graph(): 
    G = nx.MultiDiGraph()

    # -----------------------
    # LOAD JSON FILES
    # -----------------------

    for file in os.listdir(OUTPUT_DIR):

        if not file.endswith(".json"):
            continue

        file_path = os.path.join(
            OUTPUT_DIR,
            file
        )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        entities = data.get(
            "entities",
            {}
        )

        assets = entities.get(
            "assets",
            []
        )

        locations = entities.get(
            "locations",
            []
        )

        vendors = entities.get(
            "vendors",
            []
        )

        operators = entities.get(
            "operators",
            []
        )

        incidents = entities.get(
            "incidents",
            []
        )

        risk_levels = entities.get(
            "risk_levels",
            []
        )

        # -----------------------
        # ADD NODES
        # -----------------------

        for asset in assets:

            G.add_node(
                asset,
                type="asset"
            )

        for location in locations:

            G.add_node(
                location,
                type="location"
            )

        for vendor in vendors:

            G.add_node(
                vendor,
                type="vendor"
            )

        for operator in operators:

            G.add_node(
                operator,
                type="operator"
            )

        for incident in incidents:

            G.add_node(
                incident,
                type="incident"
            )

        for risk in risk_levels:

            G.add_node(
                risk,
                type="risk"
            )

        # -----------------------
        # RELATIONSHIPS
        # -----------------------

        for asset in assets:

            for incident in incidents:

                G.add_edge(
                    asset,
                    incident,
                    relationship="HAD_INCIDENT"
                )

            for location in locations:

                G.add_edge(
                    asset,
                    location,
                    relationship="LOCATED_AT"
                )

            for risk in risk_levels:

                G.add_edge(
                    asset,
                    risk,
                    relationship="HAS_RISK_LEVEL"
                )

            for operator in operators:

                G.add_edge(
                    asset,
                    operator,
                    relationship="OPERATED_BY"
                )

        for incident in incidents:

            for vendor in vendors:

                G.add_edge(
                    incident,
                    vendor,
                    relationship="INVOLVED_VENDOR"
                )

    # -----------------------
    # SAVE GRAPH
    # -----------------------

    graph_data = json_graph.node_link_data(
        G
    )

    with open(
        f"{GRAPH_DIR}/graph.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            graph_data,
            f,
            indent=4
        )

    print(
        f"Nodes: {G.number_of_nodes()}"
    )

    print(
        f"Edges: {G.number_of_edges()}"
    )

    print(
        "Graph Saved"
    )

if __name__ == "__main__": 
    build_graph()