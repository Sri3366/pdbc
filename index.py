import pymysql

try:
    #entire connection object will stored in conn variable
    conn=pymysql.connect (
        host="localhost",
        user="root",
        password="Venkatv@3"
    )
    print("database connected succesfully")
except Exception as e:
    print("error occured in connection",e)
cursor=conn.cursor()

#write queries here 

try:
    cursor.execute("create database if not exists 33r")
    print("database created succesfully")
except Exception as e:
    print("error while creating database")

def createTable():
    try:
        cursor.execute("use 33r")
        cursor.execute("""create table students(id int primary key auto_increment,
                        name varchar(100),
                        age int,
                        gender varchar(50),
                        email varchar(100))
                    """)
        print("Table created successfully")
    except Exception as e:
        print("error while creating table",e)

def insertData():
    name=input("enter student name: ")
    age=int(input("enter age :")) 
    gender=input("enter gender :")
    email=input("enter email :")
    try:
        cursor.execute("use 33r")

        query="""insert into students (name,age,gender,email) values(%s,%s,%s,%s)"""
        values=(name,age,gender,email)
        cursor.execute(query,values)

        print("Data inserted successfully into table")
    except Exception as e:
        print("error occured while inserting values")
def menu():
    print("choose 1 for creating new table:")
    print("choose 2 for inserting data")
    ip=int(input("enter choice:"))
    if ip==1:
        createTable()
    elif ip==2:
        insertData()
    else:
        print("wrong option")
menu()
conn.commit()
cursor.close()
conn.close()
