import ollama

def summarize(description):

    prompt = f"""
Summarize this industrial incident for plant management in 3 sentences.

Incident:
{description}
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]