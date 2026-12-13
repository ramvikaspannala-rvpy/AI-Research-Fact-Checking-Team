from graph.workflow import build_graph

def main():

    app = build_graph()

    print("\n========================================")
    print("   AI RESEARCH & FACT-CHECKING SYSTEM")
    print("========================================")

    while True:

        question = input(
            "\nEnter your research question (or 'exit' to quit): "
        ).strip()

        if question.lower() == "exit":
            print("System closed.")
            break

        if not question:
            print("Please enter a valid question.")
            continue

        initial_state = {
            "question": question,
            "web_evidence": "",
            "research_report": "",
            "verification_result": "",
            "verified": False,
            "retry_count": 0,
            "final_report": "",
            "error": ""
        }

        try:

            print("\nProcessing your question...")

            result = app.invoke(initial_state)

            print("\n========================================")
            print("              FINAL OUTPUT")
            print("========================================")

            print("\nRESEARCH REPORT:")
            print(result.get("research_report") or "Not generated")

            print("\nFACT-CHECK RESULT:")
            print(
                result.get("verification_result") or "Not available"
            )

            print("\nVERIFICATION STATUS:")
            print("PASS" if result.get("verified") else "FAIL")

            print("\nFINAL REPORT:")
            print(result.get("final_report") or "Not generated")

            if result.get("error"):
                print("\nSYSTEM MESSAGE:")
                print(result["error"])

            print("\n========================================")

        except Exception as e:

            print(f"\nError while processing: {e}")

        print("\nYou can enter another question.")


if __name__ == "__main__":
    main()
