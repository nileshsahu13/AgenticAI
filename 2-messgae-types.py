from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model = ChatOllama(model="llama3.2:3b")

messages = [
         SystemMessage(content="You are very trained sre and devops engineer"),
         HumanMessage(content="Explain me about agentic RAG in 50 words")
]


response = model.invoke(messages)
print(response)