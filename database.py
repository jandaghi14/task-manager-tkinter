import sqlite3


DB_Name = 'main_database.db'
def get_connection():
    return sqlite3.connect(DB_Name)
def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS info (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       title TEXT UNIQUE,
                       duration TEXT,
                       start_date_time TEXT,
                       assign_to TEXT
                   )
                   """)
    conn.commit()
    conn.close()

create_table()
    
def save_to_database(info):
    conn = get_connection()
    cursor = conn.cursor()
    title = info[0]
    duration = info[1]
    start_date_time = info[2]
    assign_to = info[3]
    try:
        cursor.execute("""
                    INSERT INTO info (title, duration, start_date_time,assign_to)
                    VALUES(?,?,?,?)
                    
                    """,(title , duration, start_date_time, assign_to))
    except Exception as e:
        print(f"Error occured during saving into database : {e}")
        return (False,0)
    
    id = cursor.execute("""
                        SELECT id FROM info WHERE title = ?
                        """,(title,)).fetchone()[0]
    conn.commit()
    conn.close()
    return (True,id)

def update_database(info):
    conn = get_connection()
    cursor = conn.cursor()
    id = info[0]
    title = info[1]
    duration = info[2]
    start_date_time = info[3]
    assign_to = info[4]
    print(info)
    try:
        cursor.execute("""
                    UPDATE info SET title=?, duration=?, start_date_time=?,assign_to=?
                    WHERE id = ?
                    
                    """,(title , duration, start_date_time, assign_to,id))
    except Exception as e:
        print(f"Error occured during updating into database : {e}")
        return False
    print(f'Database updated for item with title {title}')
    conn.commit()
    conn.close()
    return True
    

def delete_from_database(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""DELETE FROM info WHERE id = ?""",(task_id,))
    conn.commit()
    conn.close()
    



def get_all():
    conn = get_connection()
    cursor = conn.cursor()
    info =cursor.execute("""SELECT * FROM info""").fetchall()
    print(info)
    conn.close()
    return info
if __name__ == '__main__':
    get_all()