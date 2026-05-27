from langchain_ollama import OllamaLLM


llm = OllamaLLM(
    model="qwen3:4b"
)

response = llm.invoke("Explain what an invoice approval process is.")

print(response)