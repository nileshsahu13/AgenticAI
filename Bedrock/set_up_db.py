import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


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
    #save database changes
    conn.commit()

    #close resources
    cur.close()
    conn.close()

    return "Database connection established and table created successfully."

result = get_connection()
print(result)
