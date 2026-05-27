import ollama


def suggest_automations(process_text):

    prompt = f"""
    Suggest automations briefly for this process:

    {process_text}
    """

    print("RUNNING AUTOMATION ADVISOR...")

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