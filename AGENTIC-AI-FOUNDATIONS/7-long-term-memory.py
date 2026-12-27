import sqlite3

from datetime import datetime

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama

DB_NAME = "memory.db"
USER_ID = "rishav"
#1. Initialize the sqlite database

def initialize_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
         CREATE TABLE IF NOT EXISTS user_memories (
             id INTEGER PRIMARY KEY AUTOINCREMENT,
             user_id TEXT NOT NULL,
             category TEXT,
             fact TEXT NOT NULL,
             created_at TEXT,
             UNIQUE(user_id, fact)
        )
    """)
    conn.commit()
    conn.close()
    

#2.tool-save long term memory
@tool
def save_memory(category: str, fact: str) -> str:
    """ Save an important user fact or preference to persistent long term memory"""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
           INSERT OR IGNORE INTO user_memories (user_id, category, fact, created_at)
           VALUES(?, ?, ? , ?)

          """, (
          USER_ID,
          category,
          fact,
          datetime.now().isoformat()
    ))
    conn.commit()
    conn.close()
    return f"Memory saved: {fact}"

@tool
def search_memory(query: str)-> str:
    """Search users previously stored long term memories.Use those informations before answering about
      the user's personal facts.
    """
    conn = sqlite3.connect(DB_NAME)
    rows = conn.execute("""
         SELECT category, fact FROM user_memories where user_id = ? ORDER BY id DESC""", (USER_ID,)).fetchall()
    conn.close()

    if not rows:
        return "No memories were saved for this user"
    return "\n".join(f"Category: {category} | Fact: {fact}" for category, fact in rows)

llm = ChatOllama(model="llama3.2:3b")
agent = create_agent(model=llm, tools=[save_memory, search_memory],
                     system_prompt="""You are a personal AI assistant.

You have access to persistent long-term memory tools.

Rules:

1. When the user shares important personal
   information, save it using save_memory.

2. Save useful facts such as:
   profession, technologies, preferences,
   projects and goals.

3. When the user asks about previously shared
   information, call search_memory first.

4. Answer using retrieved memories.

5. Never invent personal information.

6. Do not save every casual conversation.
"""

)
def main():
    initialize_db()

    conversation_id = 1

    while True:
        print(f"conver_id: {conversation_id}")
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        if user_input.lower() == "new":
            conversation_id += 1
            print("start a new conversation")
            continue
        if not user_input:
            continue
        result = agent.invoke (
            {"messages": [{
                   "role": "user",
                    "content": user_input}]
              })
        print(f"AI: ", result["messages"][-1].content)



main()

    
    


    