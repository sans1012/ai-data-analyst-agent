import ollama


def build_query_with_llm(question, df, entities):

    metadata = []

    metadata.append(
        f"Columns: {df.columns.tolist()}"
    )

    for col in df.columns:

        if df[col].dtype == "object":

            values = (
                df[col]
                .dropna()
                .unique()[:10]
                .tolist()
            )

            metadata.append(
                f"{col}: {values}"
            )

    metadata = "\n".join(metadata)

    entity_context = "\n".join(
        [
            f"{value} belongs to {column}"
            for value, column in entities.items()
        ]
    )

    prompt = f"""
You are a Pandas expert.

DataFrame name is df.

Dataset Metadata:

{metadata}

Detected Entities:

{entity_context}

Rules:

1. Return ONLY executable pandas code.
2. No markdown.
3. No explanation.
4. Use only existing columns.
5. Use entity mappings when provided.

Question:

{question}

Answer:
"""

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    code = response["message"]["content"]

    code = code.replace(
        "```python",
        ""
    )

    code = code.replace(
        "```",
        ""
    )

    return code.strip()