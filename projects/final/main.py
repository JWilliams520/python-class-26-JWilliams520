#CS 31 Python Programming Final Project
# Jaylynn Williams 
# Date: 12/10/2026
import csv
import random
import string 

with open("Account.csv", "a+", newline='') as file:
    file.seek(0)
    if file.read() == "":
        csv_writer = csv.writer(file)
        csv_writer.writerow(['First Name','Last Name','ID Number', 'Email','Password', 'Age', 'Living Pod Number','Notes'])
print("Human Mission to Mars Account Setup System")

# Create a function to add a new Human Using inputs 

def add_human():
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        age = input("Enter your age: ")
        notes = input("Enter any notes about you: ")
        id_number = random.randint(1000, 9999)
        email = f"{first_name.lower()}.{last_name.lower()}.{id_number}@marsmission.com"
        print(email)

        password = (
            random.choice(string.ascii_uppercase) +
            random.choice(string.ascii_lowercase) +
            random.choice(string.digits) +
            random.choice(string.punctuation) +
            ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=4))
        )

        pods = ["Pod-A", "Pod-B", "Pod-C"]
        pod_count = {"Pod-A": 0, "Pod-B": 0, "Pod-C": 0}

        with open('Account.csv', 'r', newline='') as file:
          csv_reader = csv.reader(file)
          for row in csv_reader:
                    if len(row) >=8:
                        for pod in pods:
                            if row[6] == pod or row[6].startswith(pod + "-"):
                                pod_count[pod] +=1 
                                

        

        available_pods = []

        for pod in pods:
          if pod_count[pod] < 8:
                available_pods.append(pod)

        if len(available_pods) == 0:
         print("All the living pods are full. Apply again later.")
         return
        
        pod_number = random.choice(available_pods)
        pod_count[pod] += 1
        pod_number = f"{pod}-{pod_count[pod]:02d}"
        my_info = [first_name, last_name, id_number, email, password, age, pod_number, notes]

        with open('Account.csv', 'a',newline='') as file:
         csv_writer = csv.writer(file)
         csv_writer.writerow(my_info)

         print()
         print("="* 100)
         print("Mars Mission Human Account")
         print("="*100)
         print("Name:", first_name, last_name)
         print("Email:", email)
         print("Password:", password)
         print("ID Number:", id_number)
         print("Age:", age)
         print("Living Pod:", pod_number)
         print("Notes:", notes)
         print()
         print("Account Made Sucessfully")
         print("="*100)


# create a function to list all humans names and their information in a column format
account = [
['First Name','Last Name','ID Number', 'Email','Password', 'Age', 'Living Pod Number','Notes'],
['Jaleb ','Jackson', '1234', 'jaleb.jackso.1234@marsmission.com', 'Password123!', '25', 'Pod-001', 'First-time traveler'],
['Domo ','Pacific', '5678', 'domo.pacific.5678@marsmission.com', 'Password123!', '30', 'Pod-002', 'Experienced astronaut'],
['Cam ','Cameron', '9012', 'cam.cameron.9012@marsmission.com', 'Password123!', '28', 'Pod-003', 'New recruit'],
['Jordie ','Mortie', '3456', 'jordie.mortie.3456@marsmission.com', 'Password123!', '35', 'Pod-004', 'Mission commander'],
['MoJo ' 'JoJo' ,'2967', 'mojo.jojo.2967@marsmission.com', 'Password123!', '24' 'Pod-005', 'Mission Comander'],
[ 'Lida Bita','Bota Butt','9251','lidabita.bottabutt.9251@marsmission.com,''Password123!','17','Pod-006','Worker',],
['Chippy Dippy','Mippy','8874','chipydippy.mippy.8874@marsmission.com', 'Password123!', '19','Pod-007','Passenger'],
['Emerald Greed', '2159', 'emerald.greed.2159@marsmission.com', 'Password123!','20','Pod-008','Passenger'],
['Golden','Anchor','3393','golden.anchor.3393@marsmission.com','Password123!','18','Pod-001','New Recruit'],
['Passionate','Fruit','2133','passionate.fruit.2133@marsmission.com','Password123!','21','Pod-001','Worker']]

# Create a function to search for a Human by name and display their information
def find_by_name():
    last_name = input("Enter the human's last name: ")
    found_match = False
    with open('Account.csv', 'r', newline='') as file:
        csv_reader = csv.reader(file)
        for info in csv_reader:
            if len(info) >= 8 and info[1].lower() == last_name.lower():
                found_match = True
                print(f"Name: {info[0]} {info[1]}")
                print(f"ID Number: {info[2]}")
                print(f"Email: {info[3]}")  
                print(f"Age: {info[5]}")
                print(f"Living Pod Number: {info[6]}")
                print(f"Notes: {info[7]}")
            if found_match == False:
             print(f"No humans found for last name {last_name}.")
            print()


# Living pod search
def find_by_pod():
    pod_number = input("Enter the living pod number(Pod-A, Pod-B, Pod-C): ").strip()
    found_match = False
    count = 0
    with open('Account.csv', 'r', newline='') as file:
        csv_reader = csv.reader(file)
        for info in csv_reader:
            if len(info) >=8 and info[6] == pod_number:
                found_match = True
                count += 1
                print(f"Name: {info[0]} {info[1]}")
                print(f"Email: {info[3]}")
                print(f"Age: {info[5]}")
                print(f"Living Pod Number: {info[6]}")
                print(f"Notes: {info[7]}")
                
            if found_match == False:
                print(f"No humans found for living pod number {pod_number}.")

            print(f"Humans assigned: {count}")
            print(f"Spaces available: {8 - count}")
# Call function 
#add_human()
    



# Display administration Population report 
def admin_pop_report():
    admin_password = "Mars123!"
    password = input("Enter Administrator Password: ")
    if password == admin_password:
        print()
        print("="*100)
        print("Mars Mission Administrator Population Report")
        print("="*100)
        print(f"{'ID NUmber':<12}{'First Name':<18}{'Last Name:<18'}{'Email':<40}{'Password':<15}")
        print("="*100)

        with open("Account.csv", "r", newline="") as file:
            csv_reader = csv.reader(file)
            next(csv_reader, None)
            for info in csv_reader:
                if len(info)>=8:
                    print(f"{info[2]:<12}{info[0]:<18}{info[1]:<18}{info[3]:<40}{info[4]:<15}")
        print("="*100)
    else:
        print("Incorrect Administartor Password.Access Denied.")

#admin_pop_report()

# Delete Function
def delete_human():
    id_number = input("Enter the Izd number of the the human you want to delete:").strip()

    humans = []
    found_match = False

    with open("Account.csv", "r",newline="") as file:
        csv_reader = csv.reader(file)
        for info in csv_reader:
            if len(info) >= 8 and info[2] == id_number:
                found_match = True
                print(f"Human found:{info[0]}{info[1]}")
            else:
                humans.append(info)
            
            if found_match == True:
                confirm = input("Are you sure you want to delete this human? (y/n): ")
                if confirm.lower() == "yes" or confirm.strip().lower() == "y":
                
                 with open("Account.csv","w", newline="") as file:
                        csv_writer = csv.writer(file)
                        csv_writer.writerows(humans)
                        print("Human Deleted Successfully!")
            else:
              print("Deletion cancelled.")
        else:
             print("No human Found with that ID number")
#delete_human()



# Bonus Function 
def alien_abduction():
    humans = []

    with open("Account.csv", "r",newline="") as file:
        csv_reader = csv.reader(file)
        header = next(csv_reader, None)

        for info in csv_reader:
           if len(info) >= 8:
            humans.append(info)

    if len(humans) == 0:
        print("No humans available for alien abduction.")
        return

    abducted_human = random.choice(humans)

    abducted_human[7] = abducted_human[7] + "- Abducteed"

    with open("Account.csv", "w", newline="") as file:
        csv_writer = csv.writer(file)

        if header is not None:
            csv_writer.writerow(header)
            csv_writer.writerows(humans)

        print()
        print("="*60)
        print("Alien Abduction ALERT!")
        print("="*60)
        print(f"Human Abducted:{abducted_human[0]}{abducted_human[1]}")
        print(f"ID Number: {abducted_human[2]}")
        print(f"Living Pod: {abducted_human[6]}")
        print("Status: ABDUCTED")
        print("="*60)

# alien_abduction()

# Display All
def main_menu():
    while True:
        print()
        print("="*60)
        print("Human Mission To Mars")
        print("Account Setup System")
        print("="*60)
        print("1. Add Human")
        print("2. Display All Humans")
        print("3.Find Human by Last Name")
        print("4.Find Human by Living Pod")
        print("5. Adminstratioin Repot")
        print("6. Delete Human")
        print("7. Alien Abduction")
        print("8. Exit ")
        print("="* 60)
        choice = input("Enter you choice (1-8): ")

        if choice == "1":
            add_human()
        elif choice == "2":
            display_humans()
        elif choice == "3":
            find_by_name()
        elif choice == "4":
            find_by_pod()
        elif choice == "5":
            admin_pop_report()
        elif choice == "6":
            delete_human()
        elif choice == "7":
            alien_abduction()
        elif choice == "8":
            print("Thank you for using my set up system")
            break
        else: 
            print("Invalid Choice Please enter 1-8.")

def display_humans():
    print()
    print("="*100)
    print("Mars Mission Human Population")
    print(f"{'ID Number':<12}{'First Name':<18}{'Last Name':<18}{'Age':<8}{'Living Pod ':<18}{'Notes':<20}")
    print("="* 100)

    count = 0

    with open("Account.csv","r", newline="") as file:
     csv_reader = csv.reader(file)
     next(csv_reader,None)

     for info in csv_reader:
         if len(info) >8:
            print(f"{info[2]:<12}{info[0]:<18}{info[1]:<18}{info[5]:<18}{info[6]:<18}{info[7]:<20}")
            count += 1
         print("="*100)
         print(f"Total Humans:{count}")

main_menu()








