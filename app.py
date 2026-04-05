"""
Legal Chatbot - AI Legal Assistant powered by LM Studio
Connects to LM Studio local API to provide legal guidance in plain language.
"""

import requests
from openai import OpenAI

# LM Studio server URL
BASE_URL = "http://127.0.0.1:1234/v1"

# Connect to LM Studio local API
client = OpenAI(
    base_url=BASE_URL,
    api_key="dummy"
)

# System prompt combining Role, Instruction, and Constraint
SYSTEM_PROMPT = (
    "Role: You are an AI Legal Assistant helping common people "
    "understand legal terms, documents and procedures.\n\n"
    "Instruction: Always respond in simple plain language, use bullet points, "
    "keep sentences short, give a real-life example wherever possible, "
    "avoid Latin or complex legal terms.\n\n"
    "Constraint: Never give final legal verdicts or recommend specific lawyers. "
    "If question is outside legal scope reply with: "
    "'This is outside my legal advisory scope.'"
)


def check_connection():
    """Check if LM Studio server is running and reachable."""
    try:
        resp = requests.get(f"{BASE_URL}/models", timeout=5)
        if resp.status_code == 200:
            models = resp.json().get("data", [])
            if models:
                model_name = models[0].get("id", "unknown")
                print(f"  ✅ Connected to LM Studio | Model loaded: {model_name}")
            else:
                print("  ⚠️  Connected to LM Studio | No model loaded — please load a model")
            return True
        else:
            print(f"  ❌ LM Studio responded with status {resp.status_code}")
            return False
    except requests.ConnectionError:
        print("  ❌ Cannot connect to LM Studio — is the server running?")
        print(f"     Expected at: {BASE_URL}")
        return False
    except Exception as e:
        print(f"  ❌ Connection check failed: {e}")
        return False


def get_response(user_input: str) -> str:
    """Send user input along with SYSTEM_PROMPT to the model and return the response."""
    response = client.chat.completions.create(
        model="google/gemma-3-4b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content


def main():
    """Main loop: takes user input, sends to model, prints response."""
    print("=" * 60)
    print("  LegalBot - AI Legal Assistant")
    print("=" * 60)
    check_connection()
    print("=" * 60)
    print("  Type your legal question below.")
    print("  Type 'exit' or 'quit' to leave.")
    print("=" * 60)
    print()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nLegalBot: Goodbye! Stay informed about your rights. 👋")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit"):
            print("\nLegalBot: Goodbye! Stay informed about your rights. 👋")
            break

        try:
            reply = get_response(user_input)
            print(f"\nLegalBot: {reply}\n")
        except Exception as e:
            print(f"\nLegalBot: Sorry, I encountered an error: {e}\n")


if __name__ == "__main__":
    main()
