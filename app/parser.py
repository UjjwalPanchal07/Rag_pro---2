import pandas as pd

def parse_excel(file_path):

    df = pd.read_excel(file_path)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower()

    column_mapping = {}

    for col in df.columns:
        if "code" in col:
            column_mapping["code"] = col
        elif "question" in col:
            column_mapping["question"] = col
        elif "answer" in col or "response" in col:
            column_mapping["answer"] = col

    required = ["code", "question", "answer"]

    if not all(key in column_mapping for key in required):
        raise Exception(
            f"Excel must contain columns related to: {required}"
        )

    records = []

    for _, row in df.iterrows():
        records.append({
            "code": str(row[column_mapping["code"]]),
            "question": str(row[column_mapping["question"]]),
            "answer": str(row[column_mapping["answer"]])
        })

    return records
