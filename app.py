from rag import ask_question


print("======================================")
print(" DStarix Internship Guide Chatbot ")
print("======================================")

while True:

    question = input("\nAsk your question (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("\nThank you!")
        break

    answer = ask_question(question)

    print("\nAnswer:\n")
    print(answer)