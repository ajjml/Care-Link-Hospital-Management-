import mysql.connector
from tabulate import tabulate


a=mysql.connector.connect(
    user='root',
    password='ajmal@153153',
    host='localhost',
    database='project1'
)

c=a.cursor()



def patients():
    
    print("---- Patients ----")
    name=input("Enter Your Name :")
    age=int(input("Enter Your Age :"))
    gender=input("Enter Your Gender :")
    phone=int(input("Enter Your Phone number :"))
    address=input("Enter your Address :")

    sql='insert into Patients (name,age,gender,phone,address) values(%s,%s,%s,%s,%s)'
    c.execute(sql,(name,age,gender,phone,address))
    patient_id = c.lastrowid #to show last entrd patient id to get nxt id bcz it is autoincrement 
    print(f"\n✅ Patient Registered Successfully! Your Patient ID is: {patient_id}\n")
    a.commit()

# #Doctors
def doctors():
    c.execute("SELECT * FROM Doctors;")
    rows = c.fetchall()

    # Table headers
    headers = ["doctor_id", "name", "Specialization", "Phone", "Availibility"]

    # 🖥️ Display in table format
    print("\n---- Available Doctors ----")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

def appointment():

    patient_id = int(input("Enter Patient ID : "))   
    doctor_id = int(input("Enter Doctor ID : "))    
    appointment_date=input("Enter appointment Date(YYYY-MM-DD) :")
    appointment_time=input("Enter appointment time (HH:MM:SS) :")
    status = input("Enter Status (Booked/Pending/Cancelled): ")

    sql="insert into appoiments_table(patient_id, doctor_id,appointment_date,appointment_time, status) VALUES (%s,%s,%s,%s,%s)"

    c.execute(sql, (patient_id, doctor_id, appointment_date, appointment_time, status))
    a.commit()
    print("----Appointment inserted successfully!----")


    

def display():    #disply appointmnt table
    c.execute("SELECT a.doctor_id, a.patient_id,p.name,a.doctor_id,a.appointment_date,a.appointment_time,a.status FROM appoiments_table a inner join patients p where a.patient_id = p.patient_id;")
    rows = c.fetchall()

    # Table headers
    headers = ["ID", "Patient ID","Name","Doctor ID", "Date", "Time", "Status"]

    # 🖥️ Display in table format
    print("\n---- Appointments Table ----")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

while True:
    print("-----Hospital Management System-----")
    print("1.Patient Detailes \n2.Available Doctors \n3.Booking Slots \n4.Display Your Slots \n5.Exit")

    choice=int(input("Enter your choice :"))

    if  choice==1:    
        patients()
    elif  choice==2:
        doctors()
    elif  choice==3:
        appointment()
    elif  choice==4:
        display()
    elif  choice==5:
        print("Exited....")
        break

