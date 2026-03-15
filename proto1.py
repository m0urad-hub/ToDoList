import sqlite3

conn = sqlite3.connect("task.db")
cursor = conn.cursor()

# -----------------------create db--------------------------------------------------------------
cursor.execute(""" create table if not exists task(
no_task integer primary key autoincrement ,
name text ,
priority int,
due_date datetime ,
status text )
""")

# -------------------------add task to db--------------------------------------------------------
def add_task(cursor):
    name = input("Give name of task: ")
    while name == "":
        name = input("Give name of task again: ")
    
    priority = input("Give priority (high/medium/low): ")
   
    while priority not in ("high", "medium", "low"):
        priority = input("Give priority Again: ")
    

    if priority == "high":
        priority = 1
    elif priority == "medium":
        priority = 2
    else:
        priority = 3
        
    due_d = input("Give due date: ")
    
    status = input("Status (pending/done): ")
    while status not in ("pending", "done"):
        status = input("Status again: ")
        
    cursor.execute("insert into task (name,priority,due_date,status) values(?,?,?,?)", (name, priority, due_d, status))
    conn.commit()
    print("Task added.")

# --------------------------mark_task-------------------------------------------------------------
def mark(cursor):

    name2 = input("Give name of the task to mark done: ")
    
   
    if check(name2):
       
        cursor.execute("UPDATE task SET status = ? WHERE name = ?", ("done", name2))
        conn.commit()
        print(f"Task '{name2}' marked as done.")
    else:
        print("Task doesn't exist.")

# -------------------------delete-----------------------------------------------------------------
def delete(cursor):
    name3 = input("Give name to delete: ")
    if check(name3):
        #
        cursor.execute("delete from task where name = ?", (name3,))
        conn.commit()
        print("Task deleted")
    else:
        print("Task doesn't exist")

# ------------------------------check funtion-----------------------------------------------------
def check(name):
    
    cursor.execute("select count(*) from task where name = ?", (name,))
    result = cursor.fetchone()[0]
    return result > 0

# ----------------------------view_task-----------------------------------------------------------
def view(cursor):
    while True:
        type_v = input("Select the view: all / by_name / by_priority / exit: ")
        if type_v == "all":
            cursor.execute("select * from task")
            rows = cursor.fetchall()
            for row in rows:
                print(row)
        elif type_v == "by_name":
            name4 = input("Give name: ")
            if check(name4):
                
                cursor.execute("select * from task where name = ?", (name4,))
                print(cursor.fetchall())
            else:
                print("Task doesn't exist")
        elif type_v == "by_priority":
            
            cursor.execute("SELECT * FROM task ORDER BY priority DESC")
            print(cursor.fetchall())
        elif type_v == "exit":
            break
        else:
            print("Invalid request")

# -----------------------------main loop----------------------------------------------------------

while True:
    type_action = input("add_task / mark_status / delete_task / view_tasks / exit: ")
    
    if type_action == "add_task":
        add_task(cursor)
    elif type_action == "delete_task":
        delete(cursor)
    elif type_action == "mark_status":
        mark(cursor)
    elif type_action == "view_tasks": 
        view(cursor)
    elif type_action == "exit":
        break
    else:
        print("Invalid action")

conn.close()