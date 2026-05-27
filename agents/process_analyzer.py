import ollama


def analyze_process(process_text):

    prompt = f"""
    Explain the main problems in this process briefly:

    {process_text}
    """

    print("RUNNING PROCESS ANALYZER...")

    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response["message"]["content"]

    print(result)

    return result