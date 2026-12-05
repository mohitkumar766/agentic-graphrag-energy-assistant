from typing import TypedDict
from langgraph.graph import StateGraph, END

# Existing modules
from src.processing.process_document import (
    extract_text,
    enrich_document,
    save_json
)

from src.rag.build_index import build_index
from src.graph.build_graph import build_graph


# --------------------------
# STATE
# --------------------------

class PipelineState(TypedDict):

    file_path: str

    extracted_text: str

    enrichment: dict

    status: str

    errors: list


# --------------------------
# NODE 1
# --------------------------

def extract_text_node(state):

    try:

        text = extract_text(
            state["file_path"]
        )

        state["extracted_text"] = text

        return state

    except Exception as e:

        state["errors"].append(
            str(e)
        )

        state["status"] = "failed"

        return state


# --------------------------
# NODE 2
# --------------------------

def enrich_with_bedrock_node(state):

    try:

        enrichment = enrich_document(
            state["extracted_text"]
        )

        state["enrichment"] = enrichment

        return state

    except Exception as e:

        state["errors"].append(
            str(e)
        )

        state["status"] = "failed"

        return state


# --------------------------
# NODE 3
# --------------------------

def save_json_node(state):

    try:

        pdf_name = (
            state["file_path"]
            .split("/")[-1]
            .replace(".pdf", "")
        )

        save_json(
            pdf_name,
            state["enrichment"]
        )

        return state

    except Exception as e:

        state["errors"].append(
            str(e)
        )

        state["status"] = "failed"

        return state


# --------------------------
# NODE 4
# --------------------------

def index_to_faiss_node(state):

    try:

        build_index()

        return state

    except Exception as e:

        state["errors"].append(
            str(e)
        )

        state["status"] = "failed"

        return state


# --------------------------
# NODE 5
# --------------------------

def load_to_graph_node(state):

    try:

        build_graph()

        return state

    except Exception as e:

        state["errors"].append(
            str(e)
        )

        state["status"] = "failed"

        return state


# --------------------------
# ERROR HANDLER
# --------------------------

def handle_error_node(state):

    print(
        "Pipeline Error:"
    )

    print(
        state["errors"]
    )

    return state


# --------------------------
# GRAPH
# --------------------------

workflow = StateGraph(
    PipelineState
)

workflow.add_node(
    "extract_text",
    extract_text_node
)

workflow.add_node(
    "enrich_with_bedrock",
    enrich_with_bedrock_node
)

workflow.add_node(
    "save_json",
    save_json_node
)

workflow.add_node(
    "index_to_faiss",
    index_to_faiss_node
)

workflow.add_node(
    "load_to_graph",
    load_to_graph_node
)

workflow.add_node(
    "handle_error",
    handle_error_node
)

workflow.set_entry_point(
    "extract_text"
)

workflow.add_edge(
    "extract_text",
    "enrich_with_bedrock"
)

workflow.add_edge(
    "enrich_with_bedrock",
    "save_json"
)

workflow.add_edge(
    "save_json",
    "index_to_faiss"
)

workflow.add_edge(
    "index_to_faiss",
    "load_to_graph"
)

workflow.add_edge(
    "load_to_graph",
    END
)

pipeline = workflow.compile()

# --------------------------
# MAIN
# --------------------------

if __name__ == "__main__":

    result = pipeline.invoke({

        "file_path":
        "dataset/01_raw_documents/fire_reports/Fire1.pdf",

        "extracted_text": "",

        "enrichment": {},

        "status": "success",

        "errors": []

    })

    print(result)