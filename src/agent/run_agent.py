from src.agent.agent import ask_agent

# -------------------------
# CLI RUNNER
# -------------------------

def main():

    print("=" * 50)
    print("Energy Asset Risk & Compliance Agent")
    print("Type 'exit' to quit")
    print("=" * 50)

    while True:

        question = input(
            "\nAsk Question: "
        )

        if question.lower() == "exit":
            break

        response = ask_agent(
            question
        )
        print("\n" + "="*50)
        print("FINAL ANSWER")
        print("="*50)

        try:
            if isinstance(response, dict):
                messages = response.get("messages", [])

                if messages: 
                    print(messages[-1].content)
                else:
                    print(response)
            else: 
                print(response)


        except Exception as e:

            print(response)

# -------------------------
# MAIN
# -------------------------

if __name__ == "__main__":

    main()