import json
import networkx as nx
from networkx.readwrite import json_graph

GRAPH_FILE = "graph_store/graph.json"

# -----------------------
# LOAD GRAPH
# -----------------------

with open(
    GRAPH_FILE,
    "r",
    encoding="utf-8"
) as f:

    graph_data = json.load(f)

G = json_graph.node_link_graph(
    graph_data
)

# -----------------------
# QUERY 1
# -----------------------

def assets_with_incidents():

    results = []

    for node in G.nodes():

        incident_count = 0

        for _, target, data in G.out_edges(
            node,
            data=True
        ):

            if data.get(
                "relationship"
            ) == "HAD_INCIDENT":

                incident_count += 1

        if incident_count > 0:

            results.append({
                "asset": node,
                "incident_count": incident_count
            })

    return results


# -----------------------
# QUERY 2
# -----------------------

def vendors_in_incidents():

    vendors = set()

    for source, target, data in G.edges(
        data=True
    ):

        if data.get(
            "relationship"
        ) == "INVOLVED_VENDOR":

            vendors.add(target)

    return list(vendors)


# -----------------------
# QUERY 3
# -----------------------

def high_risk_assets():

    output = []

    for source, target, data in G.edges(
        data=True
    ):

        if data.get(
            "relationship"
        ) == "HAS_RISK_LEVEL":

            output.append({
                "asset": source,
                "risk": target
            })

    return output


# -----------------------
# QUERY 4
# -----------------------

def locations_and_assets():

    output = []

    for source, target, data in G.edges(
        data=True
    ):

        if data.get(
            "relationship"
        ) == "LOCATED_AT":

            output.append({
                "asset": source,
                "location": target
            })

    return output


# -----------------------
# SIMPLE NL QUERY ROUTER
# -----------------------

def query_graph(question):

    q = question.lower()

    if "vendor" in q:

        return vendors_in_incidents()

    elif "risk" in q:

        return high_risk_assets()

    elif "location" in q:

        return locations_and_assets()

    elif "asset" in q:

        return assets_with_incidents()

    else:

        return {
            "message":
            "No graph query matched."
        }


# -----------------------
# MAIN
# -----------------------

if __name__ == "__main__":

    while True:

        question = input(
            "\nGraph Question: "
        )

        if question.lower() == "exit":
            break

        result = query_graph(
            question
        )

        print("\n")
        print(
            json.dumps(
                result,
                indent=4
            )
        )