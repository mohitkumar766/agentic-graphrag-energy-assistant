import os
import json
import pdfplumber
import boto3

# -------------------------
# CONFIG
# -------------------------

MODEL_ID = "amazon.nova-lite-v1:0"

OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------------------------
# BEDROCK CLIENT
# -------------------------

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

# -------------------------
# PDF TEXT EXTRACTION
# -------------------------

def extract_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# -------------------------
# CLAUDE ENRICHMENT
# -------------------------

def enrich_document(text):

    prompt = f"""
You are an Energy Asset Risk and Compliance Intelligence Analyst.

Analyze the document and return ONLY valid JSON.

Schema:

{{
    "summary": "",
    "document_type": "",
    "entities": {{
        "assets": [],
        "locations": [],
        "vendors": [],
        "operators": [],
        "incidents": [],
        "risk_levels": [],
        "recommendations": []
    }},
    "root_causes": [],
    "contributing_causes": [],
    "compliance_findings": []
}}

Document:

{text[:50000]}
"""

    body = {
        
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    response = bedrock.converse(
        modelId=MODEL_ID,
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


# -------------------------
# SAVE JSON
# -------------------------

def save_json(document_name, data):

    output_file = os.path.join(
        OUTPUT_DIR,
        f"{document_name}.json"
    )

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(f"Saved: {output_file}")


# -------------------------
# PROCESS DOCUMENT
# -------------------------

def process_document(pdf_path):

    print(f"\nProcessing: {pdf_path}")

    extracted_text = extract_text(pdf_path)

    print("Text Extracted")

    enriched_json = enrich_document(
        extracted_text
    )
    print("\n==============NOVA RESPONSE ===========\n")
    print(enriched_json)
    print("\n ========END RESPONSE ==========\n")

    try:

        clean_json = enriched_json.replace(
            "```json", ""
        )
        clean_json = clean_json.replace(
            "```", 
            ""
        )
        clean_json = clean_json.strip() 
        structured_data = json.loads(
            clean_json
        )

    except Exception as e:
        print("JSON Parse Failed")
        print("\n RAW RESPONSE:\n")
        print(enrich_document)
        print("\nERROR:\n")
        print(e)

        return

    document_name = os.path.splitext(
        os.path.basename(pdf_path)
    )[0]
    
    structured_data["source"] = "BSEE Investigation Report" 
    structured_data["original_file"] = document_name
    save_json(
        document_name,
        structured_data
    )

    print("Completed")


# -------------------------
# MAIN
# -------------------------

if __name__ == "__main__":

    DATASET_DIR = "dataset/01_raw_documents"

    for root, dirs, files in os.walk(DATASET_DIR):

        for file in files:

            if file.lower().endswith(".pdf"):

                pdf_file = os.path.join(
                    root,
                    file
                )

                process_document(pdf_file)