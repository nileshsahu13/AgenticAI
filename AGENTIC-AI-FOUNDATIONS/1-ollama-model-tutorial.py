from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.2:3b", temperature=0.2 )

while True:

    question = input("User: ")
    if question.lower() in ["exit", "quit"]:
        break

    response = model.invoke(question)

    print("Answer:", response.content)

