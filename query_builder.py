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


def build_query( question,  intent, entities, columns):

    column = detect_column(question,columns)

    # count distinct
    if intent == "count_distinct":
        return f"df['{column}'].nunique()"

    # count

    if intent == "count":
        return f"df['{column}'].count()"

    # sum

    if intent == "sum":
        if entities:
            value = list(entities.keys())[0]
            filter_col = entities[value]
            return (f"df[df['{filter_col}']=='{value.title()}']"
                f"['{column}'].sum()" )

        return f"df['{column}'].sum()"

    return None