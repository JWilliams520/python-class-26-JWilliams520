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
                            if row[6] == pod or row[6].startswith(pod "-"):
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
['Jaleb Jackson','Jackson', '1234', 'jaleb.jackso.1234@marsmission.com', 'Password123!', '25', 'Pod-001', 'First-time traveler'],
['Domo Pacific','Pacific', '5678', 'domo.pacific.5678@marsmission.com', 'Password123!', '30', 'Pod-002', 'Experienced astronaut'],
['Cam Cameron','Cameron', '9012', 'cam.cameron.9012@marsmission.com', 'Password123!', '28', 'Pod-003', 'New recruit'],
['Jordie Mortie','Mortie', '3456', 'jordie.mortie.3456@marsmission.com', 'Password123!', '35', 'Pod-004', 'Mission commander']]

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
add_human()
    



# Display administration Population report 




# Delete Function




# Bonus Function 





