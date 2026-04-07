import ollama # type: ignore

def get_response(user_input):
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": user_input}]
    )
    return response['message']['content']