import streamlit as st
import requests

API_URL = "http://localhost:8000"

# ----------------------------
# PAGE
# ----------------------------

st.set_page_config(
    page_title="Energy Asset Risk Intelligence",
    layout="wide"
)

st.title(
    "Energy Asset Risk & Compliance Intelligence"
)

# ----------------------------
# PDF UPLOAD
# ----------------------------

st.header(
    "Upload Document"
)

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button(
        "Process Document"
    ):

        files = {
            "file":
            (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }

        response = requests.post(
            f"{API_URL}/ingest",
            files=files
        )

        st.success(
            response.json()
        )

# ----------------------------
# QUESTION SECTION
# ----------------------------

st.header(
    "Ask Questions"
)

mode = st.selectbox(
    "Select Mode",
    [
        "RAG",
        "Graph",
        "Agent"
    ]
)

question = st.text_area(
    "Question"
)

# ----------------------------
# QUERY
# ----------------------------

if st.button(
    "Submit"
):

    payload = {
        "question": question
    }

    try:

        if mode == "RAG":

            response = requests.post(
                f"{API_URL}/query/rag",
                json=payload
            )

            result = response.json()

            st.subheader(
                "RAG Answer"
            )

            st.write(
                result["answer"]
            )

        elif mode == "Graph":

            response = requests.post(
                f"{API_URL}/query/graph",
                json=payload
            )

            result = response.json()

            st.subheader(
                "Graph Result"
            )

            st.json(
                result["result"]
            )

        elif mode == "Agent":

            response = requests.post(
                f"{API_URL}/query/agent",
                json=payload
            )

            result = response.json()

            st.subheader(
                "Agent Response"
            )

            st.write(
                result["response"]
            )

    except Exception as e:

        st.error(
            f"Error: {e}"
        )

# ----------------------------
# FOOTER
# ----------------------------

st.markdown(
    "---"
)

st.caption(
    "Agentic GraphRAG Platform"
)