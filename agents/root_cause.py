import ollama

def root_cause(description):

    prompt = f"""
Identify the most probable root cause.

Incident:
{description}

Return JSON:

{{
"root_cause":"",
"confidence":0,
"recommended_action":""
}}
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]