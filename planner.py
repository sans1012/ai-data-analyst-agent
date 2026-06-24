import json
import ollama

def create_plan(question, columns):
    prompt = f''' You are a data analytics planner. 
                Dataset Columns: {columns}
                Convert the user's question into JSON.
                Return ONLY valid JSON.set
                Schema:
                {{
                    "intent": "",
                    "metric" : "",
                    "group_by": "",
                    "filters":[],
                    "limit": null
                }}
                Examples:
                Question: Top 3 categories by quantity sold in California

                Output:
                {{
                "intent" : "top_n",
                "metric" : "Quantity",
                "group_by" : "Category",
                "filters": [{{
                    "column" : "State",
                    "value" : "California"
                }}  ],
                "limit" : 3
                }}

                Question : Total sales in Texas
                Output: {{
                "intent" : "sum",
                "metric" : "Sales",
                "group_by" : "",
                "filters" : [{{
                "column" : "State",
                "value" : "Texas"
                }}
                ],
                "limit" : null
                }}

                Question" {question}
                '''
    
    response = ollama.chat(model = "qwen2.5:3b",
                           messages = [
                               {
                                "role" : "user",
                                "content" : prompt
                               }
                           ])
    content = response["message"]["content"]
    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    return json.loads(content)
