import re


def detect_column(question, columns):
    q = question.lower()
    mapping = {"sales": "Sales", 
               "profit": "Profit", 
               "quantity": "Quantity", 
               "discount": "Discount", 

               "state": "State", 
               "city": "City",
               "region": "Region", 

               "category": "Category", 
               "sub-category": "Sub-Category"}
    
    for key, value in mapping.items():
        if key in q:
            return value
    return None

def detect_group_column(question):

    q = question.lower()

    group_map = {
        "city": "City",
        "cities": "City",
        "state": "State",
        "states": "State",
        "region": "Region",
        "regions": "Region",
        "category": "Category",
        "categories": "Category",
        "segment": "Segment",
        "ship mode": "Ship Mode"
    }

    for keyword, column in group_map.items():

        if keyword in q:
            return column

    return None

def build_query( question,  intent, entities, columns):

    column = detect_column(question,columns)

    # count distinct
    if intent == "count_distinct":
        return f"df['{column}'].nunique()"

    # count

    if intent == "count":
        return f"df['{column}'].count()"

    if intent == 'groupby': 
        metric = detect_column(question, columns)
        group_col = detect_group_column(question)
        base_df = "df"

        return (
        f"{base_df}"
        f".groupby('{group_col}')"
        f"['{metric}'].sum()"
        ".sort_values(ascending=False)"
        )

    if intent == "sum":
        if entities:
            value = list(entities.keys())[0]
            filter_col = entities[value]
            return (f"df[df['{filter_col}']=='{value.title()}']"
                f"['{column}'].sum()" )

        return f"df['{column}'].sum()"
    

    if intent == 'top_n':

        metric = detect_column(question, columns)
        group_col = detect_group_column(question)
        n = extract_top_n(question)

        base_df = "df"

        if entities:

            value = list(entities.keys())[0]
            filter_col = entities[value]

            base_df = (
                f"df[df['{filter_col}']=='{value.title()}']"
            )

        return (
            f"{base_df}"
            f".groupby('{group_col}')"
            f"['{metric}'].sum()"
            ".sort_values(ascending=False)"
            f".head({n})"
    )

    return None


def extract_top_n(question):
    match = re.search(r'top\s+(\d+)', question.lower())
    if match:
        return int(match.group(1))  
    return 5