import ollama


def detect_bottlenecks(process_text):

    prompt = f"""
    Detect bottlenecks briefly in this process:

    {process_text}
    """

    print("RUNNING BOTTLENECK DETECTOR...")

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