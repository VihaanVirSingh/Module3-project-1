
#Reading student info
def OP1():
    r = open("students.txt", "r")
    print(r.read())
    r.close()
    
#option 2
def OP2():
    print("This option will overwrite the student info, are you sure you want to continue? (y/n)")
    user_choice = input("Enter your choice: ")
    while(user_choice!="y" and user_choice!="n"):
        user_choice = input()
        if user_choice == "n":
            print("Exiting program")
            exit()
        elif user_choice == "y":
            break
    print("Enter what you want to overwrite the student info with:")
    new_info = input()
    w = open("students.txt", "w")
    w.write(new_info)
    w.close()

#option 3
def OP3():
    print("Enter the student info you want to add:")
    new_info = input()
    a = open("students.txt", "a")
    a.write(new_info)
    a.close()

#option 4
def OP4():
    print("This option will delete the student info, are you sure you want to continue? (y/n)")
    user_choice = input("Enter your choice: ")
    while(user_choice!="y" and user_choice!="n"):
        user_choice = input()
        if user_choice == "n":
            print("Exiting program")
            exit()
        elif user_choice == "y":
            break
    w = open("students.txt", "w")
    w.write("")
    w.close()
    


#File editor

print("Welcome to the student info file editor, please enter the name of the file you want to edit with .txt extension")

while True:
    choice = input("Enter file name: ").strip().lower()
    if choice != "students.txt":
        print("File not found or access denied, returning to start")
        continue

    print("Continue program")

    print("Enter the option you would like to do:")
    print("1. View students info")
    print("2. Overwrite student info")
    print("3. Edit student info")
    print("4. Delete student info")
    option = input("Enter option number: ").strip()

    if option not in ["1", "2", "3", "4"]:
        print("Invalid option, returning to start")
        continue

    print("Continue program")

    if option == "1":
        OP1()
    elif option == "2":
        OP2()
    elif option == "3":
        OP3()
    elif option == "4":
        OP4()

    print("Press q to quit and c to continue")
    user_choice2 = input().strip().lower()
    while user_choice2 not in ["q", "c"]:
        user_choice2 = input().strip().lower()

    if user_choice2 == "q":
        exit()
    elif user_choice2 == "c":
        continue
    else:
        print("Invalid option, exiting program")
        exit()