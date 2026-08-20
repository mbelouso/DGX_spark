import sys
from openai import OpenAI

# Initialize OpenAI client pointing to the local NIM container
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="EMPTY"  # Local NIM does not require authentication
)

# Query local NIM server to retrieve the exact model ID string
try:
    models = client.models.list()
    model_name = models.data[0].id if models.data else "nvidia/nemotron-3-nano"
    print(f"Successfully connected to NIM server.")
    print(f"Active Model: {model_name}")
    print("=" * 50)
except Exception as e:
    print(f"Error connecting to NIM server at http://localhost:8000/v1: {e}")
    print("Ensure the Docker container is finished loading and listening on port 8000.")
    sys.exit(1)

# Maintain ongoing multi-turn conversation context
messages = [
    {
        "role": "system",
        "content": "You are Nemotron, a helpful, intelligent, and concise AI assistant."
    }
]

print("Interactive chat initialized. Type 'exit' or 'quit' to end.\n")

while True:
    try:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit"]:
            print("Session ended.")
            break

        messages.append({"role": "user", "content": user_input})
        print("\nNemotron: ", end="", flush=True)

        # Send request with real-time streaming enabled
        stream = client.chat.completions.create(
            model=model_name,
            messages=messages,
            temperature=0.6,
            max_tokens=1024,
            stream=True
        )

        full_response = ""
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                token = chunk.choices[0].delta.content
                print(token, end="", flush=True)
                full_response += token

        print()  # Newline after token stream completes
        messages.append({"role": "assistant", "content": full_response})

    except KeyboardInterrupt:
        print("\nSession interrupted. Exiting...")
        break
    except Exception as e:
        print(f"\nGeneration error: {e}")
