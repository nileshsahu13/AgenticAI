import os
import psycopg2
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.tools import tool
# from langchain_openai import ChatOpenAI

load_dotenv()
USER_ID = "user-01"
def get_connection():
    required = ("DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD")
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise RuntimeError(f"Missing database environment variables: {', '.join(missing)}")

    conn = psycopg2.connect(
        host = os.getenv("DB_HOST"),
        port = os.getenv("DB_PORT"),
        dbname = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        sslmode="require"
    )

    cur = conn.cursor()
    cur.execute("""

          CREATE TABLE IF NOT EXISTS user_facts(
               id SERIAL PRIMARY KEY,
               user_id TEXT NOT NULL,
               category TEXT,
               fact TEXT NOT NULL,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
          );
          
          """)
   
    return conn

@tool
def save_memory(category: str, fact: str) -> str:
    """Save a fact that user tells about themselves"""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
                "INSERT INTO user_facts (user_id, category, fact) VALUES (%s, %s, %s)",
                (USER_ID, category, fact)
              )
    
    conn.commit()
    cur.close()
    conn.close()
    return "User Memory Saved"

@tool
def get_memories() -> str:
    """ Get the facts from saved user_facts table about the user before answering questions"""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
          "SELECT category, fact FROM user_facts where user_id = %s",
          (USER_ID,)
       )

    rows = cur.fetchall()

    cur.close()
    conn.close()

    if not rows:
        return "no memories of this user"
    lines = []

    for category, fact in rows:
        lines.append(f"{category}: {fact}")

    return "\n".join(lines)

tools = [save_memory,get_memories]

llm = ChatOllama(model="llama3.2:3b")

# llm2 = ChatOpenAI(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))

agent = create_agent(model=llm, 
                     tools=tools, 
                     system_prompt="""
                            You are a very helpful assistant.
                            Save facts the user shares abour themselves by calling the required tool-save_memory.
                            Check saved memories by calling tool get_memories before answering any questions.
                            Do not invent any answer by yourselves.do not go to internet and give answer on your own

                              """ )
while True:
    question = input("You: ")
    if question == "exit":
        break
    result = agent.invoke({
              "messages": [
               {
                      "role": "user",
                      "content": question
                 }
              ]
            })
    answer = result
    print("AI: ", answer)

