

student=[]
def add_student():

   name=input("enter the name:")
   roll=input("enter the roll no:")
   marks=int(input("enter  marks:"))
   

   student.append ({
       "roll":roll,
       "name":name,
       "mark":marks

   })
   print("student added Succesfully!")

   def view_student():
       for s in student:
           print("/n roll no:",s["roll"])
           print("/n name:",s ["name"])
           print("/n marks:",s["marks"])
           print("/n result:","pass" if s["marks"]>= 35 else "fail")


print("Student Management System:")

while (True):
    print("/n1.add student")
    print("2. view students")
    print("3.Exit")

    choice =input ("enter the choice:")

    if choice =="1": 
       add_student()


    elif choice =="2":      
       break

    print("invalied choice")
   
