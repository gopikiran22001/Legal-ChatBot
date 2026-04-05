"""
Test script for Legal Chatbot.
Runs 5 predefined queries and saves all outputs to results.txt.
"""

from app import get_response

QUERIES = [
    "What is an FIR and how is it filed?",
    "What are my rights if I am arrested?",
    "What does a rental agreement contain?",
    "How do I file a consumer complaint?",
    "What is the difference between bail and parole?",
]


def run_tests():
    """Run all test queries and write results to results.txt."""
    results = []
    separator = "=" * 60

    print(f"\n{'=' * 60}")
    print("  LegalBot Test Runner - 5 Queries")
    print(f"{'=' * 60}\n")

    for i, query in enumerate(QUERIES, start=1):
        print(f"[{i}/5] Asking: {query}")
        try:
            reply = get_response(query)
        except Exception as e:
            reply = f"ERROR: {e}"

        block = (
            f"{separator}\n"
            f"Query {i}: {query}\n"
            f"{separator}\n\n"
            f"LegalBot: {reply}\n\n"
        )
        results.append(block)
        print(f"  ✔ Response received ({len(reply)} chars)\n")

    # Write all results to file
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write("LEGAL CHATBOT - TEST RESULTS\n")
        f.write(f"{'=' * 60}\n\n")
        for block in results:
            f.write(block)

    print(f"{'=' * 60}")
    print(f"  All 5 responses saved to results.txt")
    print(f"{'=' * 60}\n")


if __name__ == "__main__":
    run_tests()
