# Agent Design

## Agent Role

Energy Asset Risk & Compliance Intelligence Agent

The agent answers questions related to:

- Fire Incidents
- Structural Damage
- Evacuation Events
- Crane Incidents
- Damaged Safety Systems
- Fatality Investigations

---

## Tool 1

query_rag()

Purpose:

Search Vector Database

Use Cases:

- Incident summary
- Root cause analysis
- Recommendations
- Investigation details

Input:

Question

Output:

Answer from retrieved documents

---

## Tool 2

query_graph_tool()

Purpose:

Search Knowledge Graph

Use Cases:

- Asset relationships
- Risk relationships
- Vendor relationships
- Location relationships

Input:

Question

Output:

Graph relationship data

---

## Agent Decision Logic

If question asks:

"What happened?"

Use query_rag()

If question asks:

"Which asset?"

Use query_graph_tool()

If question asks:

"What asset had a fire incident?"

Use both tools

---

## Agent Goal

Provide grounded answers using:

1. Vector Search
2. Graph Search
3. Claude reasoning