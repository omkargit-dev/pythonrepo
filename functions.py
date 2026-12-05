from app import cursor, create_account, conn, sqlite3

def createtask():
    task = input('Enter task: ')

    try:
        cursor.execute('''
            INSERT INTO ToDo (Task, STATUS)
            VALUES (?, ?)
        ''', (task, 'Pending'))

        conn.commit()
        print('Task inserted successfully!')

    except sqlite3.Error as e:
        print(f'Database Error: {e}')

def listalltask():
    try:
        cursor.execute('SELECT * FROM ToDo')

        tasks = cursor.fetchall()

        if not tasks:
            print('No tasks found!')
            return

        for task in tasks:
            print(task)

    except sqlite3.Error as e:
        print(f'Database Error: {e}')

def updatestatusoftask():
    task_id = int(input('Enter task_id for update: '))
    status = input('Enter status of task: ')

    try:
        cursor.execute('''
            UPDATE ToDo
            SET STATUS = ?
            WHERE Task_Id = ?
        ''', (status, task_id))

        conn.commit()

        if cursor.rowcount > 0:
            print('Task status updated successfully!')
        else:
            print('Task ID not found.')

    except sqlite3.Error as e:
        print(f'Error: {e}')

def deletetask():
    task_id = int(input('Enter task_id to delete: '))

    try:
        cursor.execute('''
            DELETE FROM ToDo
            WHERE Task_Id = ?
        ''', (task_id,))

        conn.commit()

        if cursor.rowcount > 0:
            print('Task deleted successfully!')
        else:
            print('Task ID not found.')


    except sqlite3.Error as e:
        print(f'Error: {e}')

        