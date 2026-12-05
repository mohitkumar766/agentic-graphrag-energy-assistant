# Agentic GraphRAG Platform for Energy Asset Risk & Compliance Intelligence

## Overview

This project implements an Agentic GraphRAG platform for analyzing energy-industry incident documents.

The platform processes investigation reports using Amazon Bedrock and provides:

- Document Intelligence
- Retrieval Augmented Generation (RAG)
- Knowledge Graph (GraphRAG)
- LangGraph Agent
- FastAPI APIs
- Streamlit User Interface

---

## Technology Stack

Amazon Bedrock Claude

Amazon Titan Embeddings

pdfplumber

FAISS

NetworkX

LangGraph

FastAPI

Streamlit

Python

---

## Dataset

The dataset contains real energy-domain investigation reports including:

- Fire Incidents
- Structural Damage Incidents
- Required Evacuations
- Damaged Safety Systems
- Crane Incidents
- Fatality Investigations

---

## Architecture

PDF Documents

↓

pdfplumber

↓

Amazon Bedrock Claude

↓

JSON Enrichment

↓

FAISS Vector Store

↓

NetworkX Graph

↓

LangGraph Agent

↓

FastAPI

↓

Streamlit

---

## Folder Structure

project/

├── dataset/

├── outputs/

├── vector_store/

├── graph_store/

├── src/

│ ├── processing/

│ ├── rag/

│ ├── graph/

│ ├── pipeline/

│ ├── agent/

│ ├── api/

│ ├── ui/

│ └── design/

---

## Run Order

Step 1

process_document.py

Step 2

build_index.py

Step 3

build_graph.py

Step 4

query.py

Step 5

query_graph.py

Step 6

pipeline.py

Step 7

agent.py

Step 8

FastAPI

Step 9

Streamlit

---

## API Endpoints

GET /health

POST /query/rag

POST /query/graph

POST /query/agent

POST /ingest

---

## Author

Capstone Project
Energy Asset Risk & Compliance Intelligence