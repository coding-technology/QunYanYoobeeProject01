import pymysql
# QUN YAN  271018336
def get_conn():
    conn = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="root",
        database="yoobee_db"
    )
    return conn

def add_student(name, age, address):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("insert into student(name, age, address) VALUES (%s, %s, %s)", (name, age, address))
    conn.commit()
    cur.close()
    conn.close()
    print("added successfully")

def search_students():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("select * from student")
    rows = cur.fetchall()
    for row in rows:
        student_id = row[0]
        name = row[1]
        age = row[2]
        address = row[3]
        print(f"ID: {student_id}, Name: {name}, Age: {age}, Address: {address}")

    cur.close()
    conn.close()

def update_student(sid, name, age, address):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE student SET name=%s, age=%s, address=%s WHERE id=%s", (name, age, address, sid))
    conn.commit()
    cur.close()
    conn.close()
    print("updated successfully")

def delete_student(sid):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("delete from student where id=%s", (sid,))
    conn.commit()
    cur.close()
    conn.close()
    print("deleted successfully")

 
while True:
    print("1Add student")
    print("2Search all students")
    print("3Update student")
    print("4Delete student")
    print("5Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        address = input("Enter address: ")
        add_student(name, age, address)
    elif choice == "2":
        search_students()
    elif choice == "3":
        sid = int(input("Enter student id to update: "))
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        address = input("Enter new address: ")
        update_student(sid, name, age, address)
    elif choice == "4":
        sid = int(input("Enter student id to delete: "))
        delete_student(sid)
    elif choice == "5":
        print("Exit program")
        break
    else:
        print("Invalid option")
