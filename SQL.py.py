import psycopg2

def connect_to_db():
    # Methodical Tip: Always use 'postgres' as default user unless you changed it
    conn = psycopg2.connect(
        host="localhost",
        database="mydatabase",
        user="postgres", 
        password="temp", # Replace with your actual pgAdmin password
        port="5432"
    )
    
    cursor = conn.cursor()
    
    if cursor:
        print("✅ Connection to the database was successful.")
        
    return cursor, conn

def create_table(cursor, conn):
    create_table_query = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        age INT
    );
    """
    cursor.execute(create_table_query)
    conn.commit()
    print("✅ Table 'users' checked/created successfully.")
    # REMOVED: cursor.close() and conn.close() from here!

def create_user(cursor, conn):
    cursor.execute(
        "INSERT INTO users (name, age) VALUES (%s, %s)",
        ("thilak", 22)
    )
    conn.commit()
    print("✅ User 'thilak' inserted successfully.")

def main():
    # 1. Connect first
    cursor, conn = connect_to_db()
    
    # 2. Run your tasks
    create_table(cursor, conn)
    create_user(cursor, conn)
    
    # 3. CLOSE ONLY AT THE VERY END
    cursor.close()
    conn.close()
    print("🚀 All tasks done. Connection closed safely.")

if __name__ == "__main__":
    main()





    