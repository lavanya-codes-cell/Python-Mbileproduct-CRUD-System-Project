import mysql.connector

#connection with mysql
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="system",
    database="mobileproducts")
cursor=conn.cursor()

#add details
def add_mobile(Mobile_id,Mobile_name,Price,Colors,RAM,Mobile_Model):
    sql="Insert into products(Mobile_id,Mobile_name,Price,Colors,RAM,Mobile_Model)values(%s,%s,%s,%s,%s,%s)"
    cursor.execute(sql,(Mobile_id,Mobile_name,Price,Colors,RAM,Mobile_Model))
    conn.commit()
    print("Products are successfully stored")

#view all details
def show_mobile():
    cursor.execute("select * from products")
    for row in cursor.fetchall():
        print(row)

#view by id
def show_byMobile_id(sMobile_id):
    cursor.execute("select * from products where Mobile_id=%s",(sMobile_id,))
    res=cursor.fetchone()
    if res:
        print(res)
    else:
        print("Not Found")

#update
def update_mobile(sMobile_id,sMobile_name,sPrice,sColors,sRAM,sMobile_Model):
    sql="Update products set Mobile_name=%s,Price=%s,Colors=%s,RAM=%s,Mobile_Model=%s where Mobile_id=%s"
    cursor.execute(sql,(sMobile_name,sPrice,sColors,sRAM,sMobile_Model,sMobile_id))
    conn.commit()
    print("Products are Successfully Updated")

#deleted
def delete_mobile(sMobile_id):
    sql="delete from products where Mobile_id=%s"
    cursor.execute(sql,(sMobile_id,))
    conn.commit()
    print("Products are Deleted")

while True:
    print("1. Add Products")
    print("2. Show all Modile Products")
    print("3. Show by Products ID")
    print("4. Update Your Products")
    print("5. Delete")
    print("6. Exit")
    choice=input("Enter Your Options:")

    if choice=="1":
        i=int(input("Enter Mobile_id:"))
        n=input("Enter Mobile_name:")
        p=int(input("Enter Price:"))
        c=input("Enter Colors:")
        r=int(input("Enter RAM:"))
        m=input("Enter Mobile_Model:")
        add_mobile(i,n,p,c,r,m)
    elif choice=="2":
        show_mobile()
    elif choice=="3":
        i=int(input("Enter Mobile_id:"))
        show_byMobile_id(i)
    elif choice=="4":
        i=int(input("Enter Mobile_id:"))
        n=input("Enter Mobile_name:")
        p=int(input("Enter Price:"))
        c=input("Enter Colors:")
        r=int(input("Enter RAM:"))
        m=input("Enter Mobile_Model:")
        update_mobile(i,n,p,c,r,m)
    elif choice=="5":
        i=int(input("Enter Mobile_id:"))
        delete_mobile(i)
    elif choice=="6":
        break
    else:
        print("Invalid Option")

cursor.close()
conn.close()
        
        
    
            
