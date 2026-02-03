import mysql.connector as db

from datetime import date

con=db.connect(user='root',
               password='Anusha@2002',
               host='localhost',
               database='student_db')

cur=con.cursor()




          # ~~~~~~~~~~~~~ NUMBER VALIDATION ~~~~~~~~~~~~~~ #
          
def number_validation(phone):
    x=["9","8","7","6"]
    if len(phone)==10:
        if phone[0] in x:
            return True
        else:
            print("~~~~~ Please enter correct denomination phone number ~~~~~ ")
    else:
        print("~~~~~ Please enter correct denomination Phone Number ~~~~~ ")

        # ~~~~~~~~~~~~~~~~~ ADD STUDENT ~~~~~~~~~~~~~~~~~~~~ #

def add_student():
    name=input('Enter a student name:')
    age=int(input('Enter student age:'))
    gender=input('Enter a student gender:')
    email=input('Enter a student email:')
    while True:
        phone_no=input('Enter a student Phone_no:')
        if number_validation(phone_no)==True:
            break
    cur.execute('insert into students (name,age,gender,email,phone_no)\
                values(%s,%s,%s,%s,%s)',[name,age,gender,email,phone_no])
    con.commit()
    print()
    print('====> Student ID: ',cur.lastrowid)
    print()
    print('- - - - - Student Added Successfully - - - - -')
    print()
           # ~~~~~~~~~~~~~~ VIEW STUDENTS ~~~~~~~~~~~~~~~~ #

def view_students():
    cur.execute('select * from students')
    data=cur.fetchall()
    print("=" * 70)
    print(f'{'ID':<7}{'Name':<10}{'Age':<6}{'Gender':<10}{'E-mail':<22}{'Phone_no':<13}')
    print('='*70)
    for t in data:
        print(f'{t[0]:<7}{t[1]:<10}{t[2]:<6}{t[3]:<10}{t[4]:<22}{t[5]:<13}')
        print('-'*70)
            # ~~~~~~~~~~~~~ UPDATE STUDENT ~~~~~~~~~~~~~~~~ #
            
def update_student():
    print("1.Email Update")
    print("2.Phone Number Update")
    choice=int(input("What do you want to update(1/2): "))
    student_id=int(input("Enter a Student ID: "))
    if choice==1:
       email=input("Enter new email: ")
       cur.execute('update students set email=%s where student_id=%s',\
                        [email,student_id])
       print('<= = = = = Email Updated Successfully = = = = =>')
    
    else:
        while True:
            phone_no=input('Enter a student Phone_no:')
            if number_validation(phone_no)==True:
                break
        cur.execute('update students set phone_no=%s where student_id=%s',\
                        [phone_no,student_id])
        print("<= = = = = Phone Number Updated Successfully = = = = =>")
    con.commit()
    
    
             # ~~~~~~~~~~~~~~~~ PARTICULAR STUDENT ~~~~~~~~~~~~~~ #

def particular_student():
    student_id=input('Enter student ID:')
    cur.execute('select count(*) from students where student_id=%s',[student_id])
    data=cur.fetchone()[0]
    if data>0:
       cur.execute('select * from students where student_id=%s',[student_id])
       data=cur.fetchone()
       print(data)
    else:
        print('******* Incorrect Student ID ********')

             # ~~~~~~~~~~~~~~~~ ADD COURSES ~~~~~~~~~~~~~~~~~ #

def add_courses():
    course_name=input('Enter course name:')
    duration=int(input('Enter the duration:'))
    fees=int(input('Enter the fees:'))
    cur.execute('insert into courses(course_name,duration,fees) values(%s,%s,%s)',\
            [course_name,duration,fees])
    con.commit()
    print()
    print('- - - - - Course Added Successfully - - - - - ')
    print()
    return cur.lastrowid

             # ~~~~~~~~~~~~~~~~ VIEW COURSES ~~~~~~~~~~~~~~~~~ #

def view_courses():
    cur.execute('Select * from courses')
    data=cur.fetchall()
    print("=" * 60)
    print(f"{'ID':<10}{'Name':<20}{'Duration':<15}{'Fees':<7}")
    print("=" * 60)
    for i in data:
        print(f"{i[0]:<10}{i[1]:<20}{i[2]:<15}{i[3]:<7}")
        print("-" * 60)
    
    
             # ~~~~~~~~~~~~~~~~~ ADD ENROLLMENT ~~~~~~~~~~~~~~~ #

def add_enrollment():
    stu_id =int(input("Enter Student ID: "))
    course =input('Which course do you want(python/java..): ')
    cur.execute('select course_id from courses where course_name=%s',[course])
    data=cur.fetchone()[0]
    cur.execute('insert into enrollment(student_id,course_id,enroll_date)\
           values(%s,%s,%s)',[stu_id, data, date.today()])
    con.commit()
    print()
    print(' - - - - - Enrollment Added Successfully - - - - - ')
    print()

         # ~~~~~~~~~~~~~~~~~ VIEW ENROLLMENT ~~~~~~~~~~~~~~~~~~ #

def view_enrollment():
    cur.execute('Select * from enrollment ')
    data=cur.fetchall()
    print("=" * 60)
    print(f"{'ID':<10}{'STU_ID':<20}{'CUR_ID':<15}{'ENROLL_DATE'}")
    print("=" * 60)
    for i in data:
        print(f"{i[0]:<10}{i[1]:<20}{i[2]:<15}{i[3]}")
        print("-" * 60)
    

          # ~~~~~~~~~~~~~~~~ DELETE STUDENT ~~~~~~~~~~~~~~~~~ #

def delete_student():
    student_id=int(input('Enter student ID:'))
    cur.execute('delete from enrollment where student_id=%s',[student_id])
    con.commit()
    cur.execute('delete from students where student_id=%s',[student_id])
    con.commit()
    print()
    print('- - - - - Student Deleted Successfully - - - - - ')
    print()

          # ~~~~~~~~~~~~~~~~~~ VIEW DETAILS ~~~~~~~~~~~~~~~~~ #
    
def view_details():
    
    cur.execute('SELECT s.student_id,s.name,s.age,s.gender,s.phone_no,c.course_name,c.duration,c.fees,e.enroll_date FROM enrollment e\
           JOIN students s ON e.student_id = s.student_id JOIN courses c ON e.course_id = c.course_id')
    data=cur.fetchall()
    print("=" * 90)
    print(f"{'ID':<5}{'NAME':<10}{'AGE':<5}{'GENDER':<10}{'PH_NO':<15}{'COU_NAME':<12}{'DURATION':<10}{'FEES':<13}{'ENROLL_DATE'}")
    print("=" * 90)
    for i in data:
        print(f"{i[0]:<5}{i[1]:<10}{i[2]:<5}{i[3]:<10}{i[4]:<15}{i[5]:<12}{i[6]:<10}{i[7]:<13}{i[8]}")
        print("-" * 90)
        
        # --------------------- MAIN MENU --------------------- #
print()
print(" *********** STUDENT MANAGEMENT SYSTEM *********** ")
print()

while True:
    print("A.Management View(Admin)")
    print("B.Staff View")
    print("C.Exit")
    choice=input("Enter one option(A/B/C):")
    if choice=='A':
            user_name=input("Enter User_Name:")
            password=input("Enter Password:")
            if user_name=="Anu" and password=="Anu@2002":
                while True:
                    print("1.Add Student")
                    print("2.Add Course")
                    print("3.Add Enrollment")
                    print("4.Update Student")
                    print("5.Delete Student")
                    print("6.view Student")
                    print("7.Exit")
                    choice=int(input("Enter any choice(1/2/3/4/5/6/7): "))
                    if choice==1:
                        add_student()
                    elif choice==2:
                        add_courses()
                    elif choice==3:
                        add_enrollment()
                    elif choice==4:
                        update_student()
                    elif choice==5:
                        delete_student()
                    elif choice==6:
                        view_details()
                    elif choice==7:
                        break
                    else:
                        print(" ****** Invalid Choice ***** ")          
            else:
                print("------- Invalid Username and Password -------")

    elif choice=='B':
        while True:
            print()
            print("1.View Students")
            print("2.View Courses")
            print("3.View Enrollment")
            print("4.Particular Student")
            print("5.Exit")
            choice=int(input("Enter any choice(1/2/3/4/5): "))
            if choice==1:
                view_students()
            elif choice==2:
                view_courses()
            elif choice==3:
                view_enrollment()
            elif choice==4:
                particular_student()
            elif choice==5:
                break
            else:
                print("~~~~~~ Invalid Choice ~~~~~~ ")
                
    elif choice=='C':
        print()
        print("---------- Exiting ----------- ")
        break
    else:
        print("******* Invalid Choice ********")

cur.close()
con.close()
