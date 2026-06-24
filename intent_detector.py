def detect_intent(question):
    q = question.lower()
    intent = None

    if "how many" in q:
        intent = 'count'
    
    elif "different number" in q:
        intent = 'count_distinct'
    
    elif "distinct" in q:
        intent = 'count_distinct'

    elif "total" in q:
        intent = 'sum'
    
    elif "average" in q:
        intent = 'mean'
    
    elif "highest" in q:
        intent = 'max'
    
    elif "best" in q:
        intent = 'max'
    
    elif "lowest" in q:
        intent = 'min'
    
    elif 'by' in q:
        intent = 'groupby'
    
    if "top" in q:
        intent = 'top_n'
    return intent