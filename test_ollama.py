from ai_incident_ops.agents.llm import chat

# quick smoke test to verify that an Ollama model can be reached from the
# current environment. It is not executed as part of the automated test
# suite; run it manually if you have an Ollama daemon running locally.
if __name__ == "__main__":
    print(chat("Say hello"))