
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.tools import tool
from pydantic import BaseModel, Field
from typing import Literal, List
from langchain.agents.structured_output import ToolStrategy, ProviderStrategy


# Structured output schema
class Report(BaseModel):
    a: int
    b: int
    result: int


# Tools
@tool
def add(a: int, b: int) -> int:
    """Add 2 numbers: a and b"""
    return a + b

@tool
def multiply(a:int , b:int) -> int:
    """Multiply 2 numbers: a and b"""
    return a * b


# Initialize model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# Register tools
tools = [add, multiply]


# System prompt
system_prompt = """
You are a Maths expert from the tools only.

"""


# Create agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
    response_format=ProviderStrategy(Report)
)


# Invoke agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Add 10 and 20 .Do the addition using the tools only"
        }
    ]
})


# Extract structured response
report = response["structured_response"]

print(response['structured_response'])

