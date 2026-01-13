import mysql.connector as sql
conn = sql.connect(
  host="localhost",
  user="root",
  password="1234"
)

if conn.is_connected():
    print("sucessfully connected")

conn.cursor().execute("CREATE DATABASE gym_management")
print("Database Successfully Created")
conn.cursor().execute("USE gym_management")
conn.cursor().execute('create table trainerrecord(trainerid varchar(10),trainername char(30),specialised char(20),gender char(5),emailid varchar(40),phoneno varchar(11),qualification char(40),experience varchar(20),address char(50),salary int)')
print("trainerrecord table created")
conn.cursor().execute('create table memberrecord(memberid varchar(10),membername char(30),dateofbirth date,gender char(5),emailid varchar(40),phoneno varchar(11),address varchar(50),membershipof varchar(10),dareofregistration date,trainername char(30))')
print("memberrecord table created")
conn.cursor().execute('create table equipmentrecord(equipmentid varchar(10),equipmentname char(20),purpose varchar(30),price int,dateofpurchase date)')
print("equipmentrecord table created")
conn.commit()
print("DONE")
