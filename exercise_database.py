import pymysql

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
    sql = "insert into student(name, age, address) values (%s, %s, %s)"
    cur.execute(sql, (name, age, address))
    conn.commit()
    cur.close()
    conn.close()
    print("add success!")

def show_all():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("select * from student")
    rows = cur.fetchall()
    print("query results：", rows)
    cur.close()
    conn.close()

def update_student(sid, name, age, address):
    conn = get_conn()
    cur = conn.cursor()
    sql = "update student set name=%s, age=%s, address=%s where sid=%s"
    cur.execute(sql, (name, age, address, sid))
    conn.commit()
    cur.close()
    conn.close()
    print("update success")

def delete_student(sid):
    conn = get_conn()
    cur = conn.cursor()
    sql = "delete from student where sid=%s"
    cur.execute(sql, (sid,))
    conn.commit()
    cur.close()
    conn.close()
    print("delete success")

add_student("Tom", 20, "Auckland")
show_all()
update_student(1, "Jack", 21, "Wellington")
show_all()
delete_student(1)
show_all()
