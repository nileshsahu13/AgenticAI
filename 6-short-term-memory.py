from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


llm  = ChatOllama(model="llama3.2:3b", temperature=0.2)

# response = llm.invoke("My name is rishav")
# print(response.content)

# response = llm.invoke("What is my name")
# print(response)

# context: information supplied to llm that helps generaste a relevant response(good prompts, user prompt, prev conersation messages,
#                                                                               tool calls, tool results, rag, state)
# llm context window

# context                          memory
# info supplied to llm             info stored in memory for future use
# exist within the request         can exist across requests
# limited                          can be stored externally

# messages = []
#messages = ["what is the capital of India","the capital of india is delhi", "hows the capital city", "city is awesome"]

# while True:
#     question = input("You: ")
    
#     if question == "exit":
#         break
#     messages.append(HumanMessage(content=question))
#     response = llm.invoke(messages)
#     messages.append(response)
#     print("AI: ", response.content)

#agent memory

# a mechanism that allows ai agent to retain, retrieve and utilize info from prev interactions or executions

# Memory types:

# short term memory                long term memory
#                                   cross thread conversation

#                                    user preferences
#                                   past incidents
# thread specific

# conersation history
# tool results

# checkpoint  (in memory)                        store(aws, )

# state:
# agent-----maintains an state(messages(humnanmessage, ai message, tool message, incident_id, server))

# steps:
# agent:
# reciever user input(tell me the server web server's' memory usage)-------------->checkpointer 1(server: webserver)

# execute tool- get memory------------------------------>checkpointer(cpu:95%)

# execute tool- get cpu------------------------------>

# response----------------------->checkpointer

# In memory saver

memory = InMemorySaver() #creates an in memory checkpoint backend


agent = create_agent(model=llm, tools=[], checkpointer=memory) #enables checkpointing for the agenr

config = {
    "configurable": {
        "thread_id": "1"
    }
}

response = agent.invoke({
    "messages": [{
        "role": "user",
        "content": "My name is rishav"
    }
    ]
}, config=config)

response = agent.invoke({
    "messages": [{
        "role": "user",
        "content": "What is my name"
    }
    ]
}, config=config)


for i in response['messages']:
    print(i.pretty_print())

state = agent.get_state(config)
state_history = agent.get_state_history(config)

for checkpoint in state_history:
    print(checkpoint)
# print(state.values)


 