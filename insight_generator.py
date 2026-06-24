import ollama

def generate_insight(question, result):
    prompt = f'''You are a senior business analyst. User Question:
    {question}
Analysis Result:
{result}
Generate:
1. key finding
2. business interpretation
3. actionable recommendation

keep the response under 150 words.
'''
    response = ollama.chat(model = "qwen2.5:3b",
                           messages = [
                               {
                                   'role' : 'user',
                                   'content' : prompt
                               }
                           ])
    return response["message"]["content"]