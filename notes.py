notes={}

while True:
    print("\n1.Add notes:")
    print("2.View notes:")
    print("3.Search notes:")
    print("4.Exit")

    choice=input("enter choice:")

    if choice=="1":
            subject=input("Enter subject:")
    
            content=input("Enter notes:")
            notes[subject]=content
            print("Note saved:")
    elif choice=="2":
          for subject,content in notes.iteams():
           print(subject,":", content)

    elif choice=="3":
         subject=input("search subject")
         print(notes.get(subject,"notes not found:"))

    elif choice=="4":
         break
    else:
         print("invalied choice!")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
