import requests
from config import get_config

API_URL = "http://127.0.0.1:8000"

COMMANDS = {
    "help": "Shows available commands",
    "start": "Starts the agent",
    "status": "Shows agent status",
    "exit": "Quits the program",
}

def ask_movie_agent(query: str, api_url: str) -> str:
    response = requests.post(
       f"{api_url}/movie",
        json={"query": query},
        timeout=60
   )
    response.raise_for_status()
    print("Sent:", {"query": query})
    print("Status:", response.status_code)
    print("Response:", response.text)
    

    return response.json()["response"]


def main():
    config = get_config()
    print("Movie Agent started! 🚀")
    print(f"Using model : {config['model']}")
    print(f"Ollama host : {config['ollama_host']}")
    print("Agent started! Type 'exit' to quit.\n")

    while True:
        user_input = input(">>> ").strip().lower()

        if not user_input:
            continue

        if user_input == "exit":
            print("Shutting down...")
            break
        elif user_input == "help":
            for cmd, desc in COMMANDS.items():
                print(f"  {cmd:<10} {desc}")
        elif user_input == "start":
            print("Agent is running...")
        elif user_input == "status":
            print("Status: OK ✅")
        else:
            print("🎬 Asking movie agent...")
        try:
            answer = ask_movie_agent(user_input, API_URL)
            print(f"\n{answer}\n")
        except requests.exceptions.ConnectionError:
            print(f"❌ Could not connect to API at {API_URL}")
        except requests.exceptions.HTTPError as e:
            print(f"❌ API error: {e.response.status_code}")
            print(f"❌ Detail: {e.response.text}")  # ✅ add this line


if __name__ == "__main__":
    main()