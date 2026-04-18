import psycopg2, os 
from dotenv import load_dotenv

load_dotenv()

def get_connection ():
    conn = psycopg2.connect(
        host = os.getenv("DB_HOST"),
        port = os.getenv("DB_PORT"),
        user = os.getenv("DB_USER"),
        dbname = os.getenv("DB_NAME"),
        password = os.getenv("DB_PASS"), 
        sslmode = os.getenv("DB_SSLMODE")
    )

    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(""" 
                create table if not exists pets 
                (
                     id serial primary key, 
                     name varchar(200),
                     animal varchar(200),
                     age int
                )
            """)
    
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Table ready!")