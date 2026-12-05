from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import shutil
import os

from src.rag.query import generate_answer
from src.graph.query_graph import query_graph
from src.agent.agent import ask_agent
from src.pipeline.pipeline import pipeline

app = FastAPI(
    title="Energy Asset Risk & Compliance Intelligence"
)

UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)

# ----------------------------
# REQUEST MODEL
# ----------------------------

class QuestionRequest(BaseModel):

    question: str


# ----------------------------
# HEALTH
# ----------------------------

@app.get("/health")
def health():

    return {
        "status": "ok"
    }


# ----------------------------
# RAG
# ----------------------------

@app.post("/query/rag")
def query_rag(
    request: QuestionRequest
):

    answer = generate_answer(
        request.question
    )

    return {
        "answer": answer
    }


# ----------------------------
# GRAPH
# ----------------------------

@app.post("/query/graph")
def graph_query(
    request: QuestionRequest
):

    result = query_graph(
        request.question
    )

    return {
        "result": result
    }


# ----------------------------
# AGENT
# ----------------------------

@app.post("/query/agent")
def agent_query(
    request: QuestionRequest
):

    result = ask_agent(
        request.question
    )

    return {
        "response": str(result)
    }


# ----------------------------
# INGEST
# ----------------------------

@app.post("/ingest")
async def ingest_document(
    file: UploadFile = File(...)
):

    save_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(
        save_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    pipeline.invoke({

        "file_path":
        save_path,

        "extracted_text": "",

        "enrichment": {},

        "status": "success",

        "errors": []

    })

    return {

        "message":
        "Document Processed",

        "file":
        file.filename

    }