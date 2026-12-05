import json
import pickle
import boto3
import faiss
import numpy as np

VECTOR_DIR = "vector_store"

EMBED_MODEL = "amazon.titan-embed-text-v1"
CHAT_MODEL = "amazon.nova-lite-v1:0"

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

# ------------------
# LOAD FAISS
# ------------------

index = faiss.read_index(
    f"{VECTOR_DIR}/faiss.index"
)

with open(
    f"{VECTOR_DIR}/chunks.pkl",
    "rb"
) as f:
    chunks = pickle.load(f)

with open(
    f"{VECTOR_DIR}/metadata.pkl",
    "rb"
) as f:
    metadata = pickle.load(f)

# ------------------
# GET EMBEDDING
# ------------------

def get_embedding(text):

    body = {
        "inputText": text
    }

    response = bedrock.invoke_model(
        modelId=EMBED_MODEL,
        body=json.dumps(body)
    )

    result = json.loads(
        response["body"].read()
    )

    return result["embedding"]

# ------------------
# SEARCH
# ------------------

def search(question, top_k=3):

    embedding = get_embedding(question)

    embedding = np.array(
        [embedding],
        dtype="float32"
    )

    distances, indices = index.search(
        embedding,
        top_k
    )

    results = []

    for idx in indices[0]:

        results.append({

            "chunk": chunks[idx],
            "source": metadata[idx]["source"]
        })

    return results

# ------------------
# ASK CLAUDE
# ------------------

def generate_answer(question):

    retrieved_docs = search(question)

    context = ""

    for item in retrieved_docs:

        context += f"""

SOURCE:
{item['source']}

CONTENT:
{item['chunk']}

"""

    prompt = f"""
You are an Energy Asset Risk and Compliance Analyst.

Answer the question using only the provided context.

Question:
{question}

Context:
{context}

Provide:
1. Answer
2. Key Findings
3. Source Documents Used
"""


    response = bedrock.converse(
        modelId = CHAT_MODEL, 
        messages=[
            {
                "role": "user", 
                "content": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    )
    return response["output"]["message"]["content"][0]["text"]



# ------------------
# MAIN
# ------------------

if __name__ == "__main__":

    while True:

        question = input(
            "\nAsk Question: "
        )

        if question.lower() == "exit":
            break

        answer = generate_answer(
            question
        )

        print("\n")
        print(answer)