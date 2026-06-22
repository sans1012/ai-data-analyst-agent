def build_value_map(df):
    value_to_column = {}
    for col in df.columns:
        if df[col].dtype == "object":
            unique_values = df[col].dropna().unique()
            for value in unique_values:
                value_to_column[str(value).lower()] = col
    return value_to_column


def detect_entities(question, value_map):
    question = question.lower()
    entities = {}
    for value, column in value_map.items():
        if value in question:
            entities[value] = column
    return entities


