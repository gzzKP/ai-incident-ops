import ollama

def classify_incident(description):

    prompt = f"""
You are an industrial reliability engineer.

Classify the incident into one category:

Mechanical Failure
Electrical Failure
Process Deviation
Human Error
Sensor Fault

Incident:
{description}

Return JSON:

{{"classification":""}}
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]