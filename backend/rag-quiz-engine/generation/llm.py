
import ollama


def generate_response(
    prompt: str,
    model: str = "qwen3:4b"
) -> str:

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content
