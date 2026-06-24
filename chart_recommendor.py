

def recommend_chart(plan):

    intent = plan.get("intent")

    if intent == "top_n":
        return {
            "chart_type": "bar"
        }

    if intent == "groupby":
        return {
            "chart_type": "bar"
        }

    if intent == "mean":
        return {
            "chart_type": "bar"
        }

    if intent == "sum":
        return {
            "chart_type": "indicator"
        }

    return {
        "chart_type": "table"
    }