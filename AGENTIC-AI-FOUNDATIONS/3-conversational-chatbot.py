from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage


model = ChatOllama(model="llama3.2:3b", temperature=0.2, top_p=0.9, max_tokens = 200, top_k=12)


messgae =   [SystemMessage(content="You are very trained sre and devops engineer and give response in 20 words only")]


while True:
    question = input("You: ")
    if question.lower() in ["exit", "quit"]:
        break

    messgae.append(HumanMessage(content=question))
    response = model.invoke(messgae)
    #messgae.append(response)
    print(response.content)