import os
import json
import pickle
import boto3
import faiss
import numpy as np

OUTPUT_DIR = "outputs"
VECTOR_DIR = "vector_store"

os.makedirs(VECTOR_DIR, exist_ok=True)

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

EMBED_MODEL = "amazon.titan-embed-text-v1"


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


def chunk_text(text, chunk_size=1000):

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunks.append(
            text[i:i + chunk_size]
        )

    return chunks


def build_index():
    all_chunks = []
    metadata = []

    for file in os.listdir(OUTPUT_DIR):

        if file.endswith(".json"):

            path = os.path.join(
                OUTPUT_DIR,
                file
            )

            with open(path, "r", encoding="utf-8") as f:

                data = json.load(f)

            text = json.dumps(
                data,
                ensure_ascii=False
            )

            chunks = chunk_text(text)

            for chunk in chunks:

                all_chunks.append(chunk)

                metadata.append({
                    "source": file
                })

    print(f"Chunks: {len(all_chunks)}")

    embeddings = []

    for chunk in all_chunks:

        vector = get_embedding(chunk)

        embeddings.append(vector)

    embeddings_np = np.array(
        embeddings,
        dtype="float32"
    )

    dimension = len(embeddings[0])

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(embeddings_np)

    faiss.write_index(
        index,
        f"{VECTOR_DIR}/faiss.index"
    )
    print("Metadata Count:", len(metadata))
    print("Chunk Count:", len(all_chunks))

    with open(
        f"{VECTOR_DIR}/metadata.pkl",
        "wb"
    ) as f:

        pickle.dump(
            metadata,
            f
        )

    with open(
        f"{VECTOR_DIR}/chunks.pkl",
        "wb"
    ) as f:

        pickle.dump(
            all_chunks,
            f
        )

    print("FAISS Index Saved")

if __name__== "__main__": 
    build_index()