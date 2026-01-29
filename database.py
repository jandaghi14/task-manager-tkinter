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
                       assign_to TEXT,
                       category TEXT,
                       status TEXT DEFAULT 'pending' 
                   )
                   """)
    conn.commit()
    conn.close()

create_table()
#===========================================================================================    
def save_to_database(info):
    conn = get_connection()
    cursor = conn.cursor()
    title = info[0]
    duration = info[1]
    start_date_time = info[2]
    assign_to = info[3]
    category = info[4]
    # status = info[5]
    try:
        cursor.execute("""
                    INSERT INTO info (title, duration, start_date_time,assign_to,category)
                    VALUES(?,?,?,?,?)
                    
                    """,(title , duration, start_date_time, assign_to,category))
        id = cursor.execute("""
                            SELECT id FROM info WHERE title = ?
                            """,(title,)).fetchone()[0]
        conn.commit()
        return (True,id)
    except Exception as e:
        print(f"Error occured during saving into database : {e}")
        return (False,0)
    finally:
        conn.close()
#===========================================================================================
def update_database(info):
    conn = get_connection()
    cursor = conn.cursor()
    id = info[0]
    title = info[1]
    duration = info[2]
    start_date_time = info[3]
    assign_to = info[4]
    category = info[5]
    status = info[6]
    print(info)
    try:
        cursor.execute("""
                    UPDATE info SET title=?, duration=?, start_date_time=?,assign_to=?,category=?, status=?
                    WHERE id = ?
                    
                    """,(title , duration, start_date_time, assign_to,category,status,id))
        conn.commit()
        print(f'Database updated for item with title {title}')
        return True
    
    except Exception as e:
        print(f"Error occured during updating into database : {e}")
        return False
    finally:
        conn.close()
#===========================================================================================
def delete_from_database(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""DELETE FROM info WHERE id = ?""",(task_id,))
        conn.commit()
    finally:    
        conn.close()
#===========================================================================================
def get_stats(status):
    conn = get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                            SELECT * FROM info WHERE status = ?
                            """,(status,)).fetchall()
    # print(result)
    conn.commit()
    conn.close()
    return result
#===========================================================================================
def get_duration(duration):
    conn = get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                            SELECT * FROM info WHERE duration = ?
                            """,(duration,)).fetchall()
    # print(result)
    conn.close()
    return result
#===========================================================================================
def get_category(category):
    conn = get_connection()
    cursor = conn.cursor()
    result = cursor.execute("""
                            SELECT * FROM info WHERE category = ?
                            """,(category,)).fetchall()
    # print(result)
    conn.close()
    return result
#===========================================================================================

def get_all():
    conn = get_connection()
    cursor = conn.cursor()
    info =cursor.execute("""SELECT * FROM info""").fetchall()
    print(info)
    conn.close()
    return info

if __name__ == '__main__':
    get_all()