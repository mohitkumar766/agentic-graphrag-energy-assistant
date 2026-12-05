from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool
from langchain_aws import ChatBedrockConverse

from src.rag.query import generate_answer
from src.graph.query_graph import query_graph

# -------------------------
# BEDROCK LLM
# -------------------------

llm = ChatBedrockConverse(
    #model="anthropic.claude-3-haiku-20240307-v1:0",
    model = "amazon.nova-lite-v1:0",
    region_name="us-east-1"
)

# -------------------------
# TOOL 1
# -------------------------

@tool
def query_rag(question: str) -> str:
    """
    Use for document-based questions.
    Searches RAG vector store.
    """
    return generate_answer(question)

# -------------------------
# TOOL 2
# -------------------------

@tool
def query_graph_tool(question: str) -> str:
    """
    Use for graph relationship questions.
    """
    result = query_graph(question)
    return str(result)

# -------------------------
# TOOLS
# -------------------------

tools = [
    query_rag,
    query_graph_tool
]

# -------------------------
# SYSTEM PROMPT
# -------------------------

SYSTEM_PROMPT = """
You are an Energy Asset Risk and Compliance Intelligence Agent.

Available Tools:

1. query_rag
   Use for:
   - incident details
   - root causes
   - recommendations
   - document summaries

2. query_graph_tool
   Use for:
   - relationships
   - assets
   - vendors
   - locations
   - risk levels

If required,
use both tools.

Always provide a final answer.
"""

# -------------------------
# AGENT
# -------------------------

agent = create_react_agent(
    llm,
    tools
)

# -------------------------
# RUN
# -------------------------

def ask_agent(question):

    response = agent.invoke(

        {
            "messages": [
                (
                    "system",
                    SYSTEM_PROMPT
                ),
                (
                    "user",
                    question
                )
            ]
        }

    )

    return response

# -------------------------
# TEST
# -------------------------

if __name__ == "__main__":

    question = """
    Give me a risk summary
    of all fire incidents.
    """

    result = ask_agent(
        question
    )

    print(result)