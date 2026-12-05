import sqlite3
conn=sqlite3.connect('todo.db')
cursor=conn.cursor()

import sqlite3

conn = sqlite3.connect('todo.db')
cursor = conn.cursor()

def create_account():
    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ToDo(
                Task_Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Task TEXT NOT NULL,
                STATUS TEXT NOT NULL DEFAULT 'Pending'
                CHECK(STATUS IN ('Completed','Pending','Processing')),
                CREATED_AT DATETIME DEFAULT CURRENT_TIMESTAMP
            );
        ''')
        conn.commit()

    except sqlite3.OperationalError as e:
        print(f'Error: {e}')

create_account()


