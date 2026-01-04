import os
from dotenv import load_dotenv

load_dotenv()  # Load API key from .env

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def main():
    print("Welcome to the Clinic Chatbot!")
    name = input("What is your name? ")
    print(f"Hello, {name}! How can I help you today?")

    while True:
        query = input("You: ")
        if query.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        # For now, just echo
        print(f"Chatbot: You said '{query}'")

if __name__ == "__main__":
    main()