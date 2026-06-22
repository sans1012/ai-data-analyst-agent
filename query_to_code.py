import pandas as pd
import ollama
from intent_detector import detect_intent
from entity_detector import (build_value_map, detect_entities)
from query_builder import build_query
from llm_query_builder import ( build_query_with_llm)

df = pd.read_csv("data/SampleSuperstore.csv")
question = input("Enter your question: ")

intent = detect_intent(question)
value_map = build_value_map(df)
entities = detect_entities(question, value_map)
generated_code = build_query(
    question,
    intent,
    entities,
    df.columns
)

if generated_code is None:

    print(
        "\nRule Engine failed."
    )

    print(
        "Switching to LLM..."
    )

    generated_code = (
        build_query_with_llm(
            question,
            df,
            entities
        )
    )

    
print('\n Intent:', intent)
print('\n Entities:', entities)
print('\n Generated Code:', generated_code)

result = eval(generated_code)
print('\n Result:', result)
