


import mysql.connector as mysqli
conn = mysqli.connect(host="localhost",user="root",passwd="cj326158",database="gym_management",auth_plugin="mysql_native_password")
if(conn.is_connected()):
    print("SUCCESSFULLY CONNECTED TO MYSQL DATABASE")
print("*******************************************************")
print("WELCOME TO GYM MANAGEMENT SYSTEM")
print("*******************************************************")

def trainerrecord():
    print("==========================")
    print("TRAINER RECORD")
    print("==========================")
    print("1. FOR INSERT TRAINER RECORD")
    print("2. FOR VIEW TRAINER RECORD")
    print("3. FOR SEARCH TRAINER RECORD")
    print("4. FOR UPDATE TRAINER RECORD")
    print("5. FOR DELETE TRAINER RECORD")
    ch = int(input("Enter your choice: "))
    if ch==1:
        trainerid = int(input("Enter trainer id: "))
        trainername = input("Enter trainer name: ")
        specialised = input("Enter specialisation field: ")
        gender = input("Enter gender: ")
        emailid = input("Enter email id: ")
        phoneno = int(input("Enter phone no: "))
        qualification = input("Enter qualification: ")
        experience = input("Enter experience: ")
        address = input("Enter address: ")
        salary = int(input("Enter salary: "))
        query = "insert into trainerrecord values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        t = (trainerid,trainername,specialised,gender,emailid,phoneno,qualification,experience,address,salary)
        cur = conn.cursor()
        cur.execute(query,t)
        conn.commit()
    elif ch==2:
        query = "select * from trainerrecord"
        cur = conn.cursor()
        cur.execute(query)
        m = cur.fetchall()
        for i in m:
            print("TRAINER ID:",i[0])
            print("TRAINER NAME:",i[1])
            print("SPECIALISED:",i[2])
            print("GENDER:",i[3])
            print("EMAILID:",i[4])
            print("PHONENO:",i[5])
            print("QLUALIFICATION:",i[6])
            print("EXPERIENCE:",i[7])
            print("ADDRESS:",i[8])
            print("SALARY:",i[9])    
    elif ch==3:
        trainername = input("Enter trainername whose trainer record you want to view: ")
        query = "select * from trainerrecord where trainername = %s"
        t = (trainername,)
        cur = conn.cursor()
        cur.execute(query,t)
        m = cur.fetchall()
        for i in m:
            print("TRAINER ID:",i[0])
            print("TRAINER NAME:",i[1])
            print("SPECIALISED:",i[2])
            print("GENDER:",i[3])
            print("EMAILID:",i[4])
            print("PHONENO:",i[5])
            print("QLUALIFICATION:",i[6])
            print("EXPERIENCE:",i[7])
            print("ADDRESS:",i[8])
            print("SALARY:",i[9])    
    elif ch==4:
        trainerid = input("Enter trainer id whose trainer record you want to update: ")
        print("1. FOR UPDATE TRAINER NAME")
        print("2. FOR UPDATE SPECIALISED")
        print("3. FOR UPDATE GENDER")
        print("4. FOR UPDATE EMAILID")
        print("5. FOR UPDATE PHONENO")
        print("6. FOR UPDATE QUALIFICATION")
        print("7. FOR UPDATE EXPERIENCE")
        print("8. FOR UPDATE ADDRESS")
        print("9. FOR UPDATE SALARY")
        choice = int(input("Enter your choice: "))
        if choice==1:
            trainername = input("Enter trainer name: ")
            query = "update trainerrecord set trainername = %s where trainerid = %s"
            t = (trainername,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==2:
            specialisation = input("Enter specialised: ")
            query = "update trainerrecord set  = %s where trainerid = %s"
            t = (specialisation,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==3:
            gender = input("Enter gender: ")
            query = "update trainerrecord set gender = %s where trainerid = %s"
            t = (gender,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==4:
            emailid = input("Enter emailid: ")
            query = "update trainerrecord set emailid = %s where trainerid = %s"
            t = (emailid,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==5:
            phoneno = int(input("Enter phoneno: "))
            query = "update trainerrecord set phoneno = %s where trainerid = %s"
            t = (phoneno,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==6:
            qualification = input("Enter qualification: ")
            query = "update trainerrecord set qualification = %s where trainerid = %s"
            t = (qualification,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==7:
            experience = input("Enter experience: ")
            query = "update trainerrecord set experience = %s where trainerid = %s"
            t = (experience,trainerid)
            cur =conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==8:
            address = input("Enter address: ")
            query = "update trainerrecord set address = %s where trainerid = %s"
            t = (address,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice ==9:
            salary = int(input("Enter salary: "))
            query = "update trainerrecord set salary = %s where trainerid = %s"
            t = (salary,trainerid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()             
    elif ch==5:
            trainerid = input("Enter trainer id whose trainer record you want to delete: ")
            query = "delete from trainerrecord where trainerid = %s"
            t = (trainerid,)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
def memberrecord():
    print("==========================")
    print("MEMBER RECORD")
    print("==========================")
    print("1. FOR INSERT MEMBER RECORD")
    print("2. FOR VIEW MEMBER RECORD")
    print("3. FOR SEARCH MEMBER RECORD")
    print("4. FOR UPDATE MEMBER RECORD")
    print("5. FOR DELETE MEMBER RECORD")
    ch = int(input("Enter your choice: "))
    if ch==1:
        memberid = input("Enter member id: ")
        membername = input("Enter member name: ")
        dateofbirth = input("Enter date of birth: ")
        gender = input("Enter gender: ")
        emailid = input("Enter email id: ")
        phoneno = input("Enter phone no: ")
        address = input("Enter address: ")          
        membershipof = input("Enter the membership member wants to opt: ")
        dateofregistration= input("Enter date of registration: ")
        trainername = input("Enter trainer name who trains the member: ")
        query = "insert into memberrecord values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        t = (memberid,membername,dateofbirth,gender,emailid,phoneno,address,membershipof,dateofregistration,trainername)
        cur = conn.cursor()
        cur.execute(query,t)
        conn.commit()
    elif ch==2:
        query = "select * from memberrecord"
        cur = conn.cursor()
        cur.execute(query)
        m = cur.fetchall()
        for i in m:
            print("MEMBER ID:",i[0])
            print("MEMBER NAME:",i[1])
            print("DATE OF BIRTH:",i[2])
            print("GENDER:",i[3])
            print("EMAIL ID:",i[4])
            print("PHONE NO:",i[5])
            print("ADDRESS:",i[6])
            print("MEMBERSHIP OF:",i[7])
            print("DATE OF REGISTRATION:",i[8])
            print("TRAINER NAME:",i[9])
    elif ch==3:
        memberid = input("Enter member id whose member record you want to view")
        query = "select * from memberrecord where memberid = %s"
        t = (memberid,)
        cur = conn.cursor()
        cur.execute(query,t)
        m = cur.fetchall()
        for i in m:
            print("MEMBER ID:",i[0])
            print("MEMBER NAME:",i[1])
            print("DATE OF BIRTH:",i[2])
            print("GENDER:",i[3])
            print("EMAIL ID:",i[4])
            print("PHONE NO:",i[5])
            print("ADDRESS:",i[6])
            print("MEMBERSHIP OF:",i[7])
            print("DATE OF REGISTRATION:",i[8])
            print("TRAINER NAME:",i[9])
    elif ch==4:
         memberid = input("Enter member id whose member record you want to update")
         print("1. FOR UPDATE MEMBER NAME")
         print("2. FOR UPDATE DATE OF BIRTH")
         print("3. FOR UPDATE GENDER")
         print("4. FOR UPDATE EMAIL ID")
         print("5. FOR UPDATE PHONE NO")
         print("6. FOR UPDATE ADDRESS")
         print("7. FOR UPDATE MEMBERSHIP OF")
         print("8. FOR UPDATE DATE OF REGISTRATION")
         print("9. FOR UPDATE TRAINER NAME")
         choice = int(input("Enter your choice"))
         if choice==1:
             membername = input("Enter member name: ")
             query = "update memberrecord set membername = %s where memberid = %s"
             t = (membername,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==2:
             dateofbirth = input("Enter date of birth: ")
             query = "update memberrecord set dateofbirth = %s where memberid = %s"
             t = (dateofbirth,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==3:
             gender = input("Enter gender: ")
             query = "update memberrecord set gender = %s where memberid = %s"
             t = (gender,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==4:
             emailid = input("Enter email id: ")
             query = "update memberrecord set emailid = %s where memberid = %s"
             t = (emailid,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==5:
             phoneno = input("Enter phone no: ")
             query = "update memberrecord set phoneno = %s where memberid = %s"
             t = (phoneno,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==6:
             address = input("Enter address: ")
             query = "update memberrecord set address = %s where memberid = %s"
             t = (address,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==7:
             membershipof= input("Enter the membership member wants to opt is: ")
             query = "update memberrecord set membershipof = %s where memberid = %s"
             t = (membershipof,memberid)
             cur =conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==8:
             dateofregistration = input("Enter date of registration: ")
             query = "update memberrecord set dateofregistration = %s where memberid = %s"
             t = (dateofregistration,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
         elif choice==9:
             doctorname = input("Enter trainer name who trains the member: ")
             query = "update memberrecord set trainername = %s where memberid = %s"
             t = (trainername,memberid)
             cur = conn.cursor()
             cur.execute(query,t)
             conn.commit()
    elif ch==5:
        memberid = input("Enter member id whose member record you want to delete: ")
        query = "delete from memberrecord where memberid = %s"
        t = (memberid,)
        cur = conn.cursor()
        cur.execute(query,t)
        conn.commit()
def equipmentrecord():
    print("==========================")
    print("EQUIPMENT RECORD")
    print("==========================")
    print("1. FOR INSERT EQUIPMENT RECORD")
    print("2. FOR VIEW EQUIPMENT RECORD")
    print("3. FOR SEARCH EQUIPMENT RECORD")
    print("4. FOR UPDATE EQUIPMENT RECORD")
    print("5. FOR DELETE EQUIPMENT RECORD")
    ch = int(input("Enter your choice:"))
    if ch==1:
        equipmentid = input("Enter equipment id: ")
        equipmentname = input("Enter equipment name: ")
        purpose = input("Enter purpose: ")
        price = int(input("Enter price: "))
        dateofpurchase = input("Enter date of purchase: ")
        query = "insert into equipmentrecord values(%s,%s,%s,%s,%s)"
        cur = conn.cursor()
        t = (equipmentid,equipmentname,purpose,price,dateofpurchase)
        cur.execute(query,t)
        conn.commit()
    elif ch==2:
        query = "select * from equipmentrecord"
        cur = conn.cursor()
        cur.execute(query)
        p = cur.fetchall()
        for i in p:
            print("EQUIPMENT ID:",i[0])
            print("EQUIPMENT NAME:",i[1])
            print("PURPOSE:",i[2])
            print("PRICE:",i[3])
            print("DATE OF PURCHASE:",i[4])
    elif ch==3:
        equipmentid = input("Enter equipment id whose equipment record you want to view: ")
        query = "select * from equipmentrecord where equipmentid = %s"
        t = (equipmentid,)
        cur = conn.cursor()
        cur.execute(query,t)
        p = cur.fetchall()
        for i in p:
            print("EQUIPMENT ID:",i[0])
            print("EQUIPMENT NAME:",i[1])
            print("PURPOSE:",i[2])
            print("PRICE:",i[3])
            print("DATE OF PURCHASE:",i[4])
    elif ch==4:
        equipmentid = input("Enter equipment id whose equipment record you want to update: ")
        print("1. FOR UPDATE EQUIPMENT NAME")
        print("2. FOR UPDATE PURPOSE")
        print("3. FOR UPDATE PRICE")
        print("4. FOR UPDATE DATE OF PURCHASE")
        choice = int(input("Enter your choice:"))
        if choice==1:
            equipmentname = input("Enter equipment name: ")
            query = "update equipmentrecord set equipmentname = %s where equipmentid = %s"
            t = (equipmentname,equipmentid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==2:
            purpose = input("Enter purpose: ")
            query = "update equipmentrecord set purpose = %s where equipmentid = %s"
            t = (purpose,equipmentid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==3:
            price = int(input("Enter price: "))
            query = "update equipmentrecord set price = %s where equipmentid = %s"
            t = (price,equipmentid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
        elif choice==4:
            dateofpurchase = input("Enter date of purchase: ")
            query = "update equipmentrecord set dateofpurchase = %s where equipmentid = %s"
            t = (dateofpurchase,equipmentid)
            cur = conn.cursor()
            cur.execute(query,t)
            conn.commit()
    elif ch==5:
        equipmentid = input("Enter equipment id whose equipment record you want to delete: ")
        query = "delete from equipmentrecord where equipmentid = %s"
        t = (equipmentid,)
        cur = conn.cursor()
        cur.execute(query,t)
        conn.commit()
f=1    
while f==1:
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("1. FOR TRAINER RECORD")
    print("2. FOR MEMBER RECORD")
    print("3. FOR EQUIPMENT RECORD")
    print("4. FOR EXIT")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~")
    ch = int(input("Enter your choice: "))
    if ch==1:
        trainerrecord()
    elif ch==2:
        memberrecord()
    elif ch==3:
        equipmentrecord()
    elif ch==4:
        exit()
        f=0

        
# In[ ]:

                                                  



