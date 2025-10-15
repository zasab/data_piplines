import os
import time
import psycopg2

def hello(msg: str) -> str:
    return f"Hello, {msg}!"

def run_db_demo():
    # env vars aus docker-compose
    host = os.getenv("DB_HOST", "db")
    user = os.getenv("DB_USER", "postgres")
    pwd  = os.getenv("DB_PASSWORD", "postgres")
    db   = os.getenv("DB_NAME", "demo")

    # Warten, bis Postgres bereit ist (einfacher Retry)
    for _ in range(10):
        try:
            conn = psycopg2.connect(host=host, user=user, password=pwd, dbname=db)
            break
        except Exception:
            time.sleep(2)
    else:
        raise RuntimeError("DB nicht erreichbar")

    with conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS demo_items(
                    id SERIAL PRIMARY KEY,
                    name TEXT
                );
            """)
            cur.execute("INSERT INTO demo_items(name) VALUES (%s);", ("hello",))
            cur.execute("SELECT COUNT(*) FROM demo_items;")
            count = cur.fetchone()[0]
            print(f"Rows in demo_items: {count}")
    conn.close()

if __name__ == "__main__":
    print(hello("Data Engineer"))
    run_db_demo()
