#CS 31 Python Programming Final Project
# Jaylynn Williams 
# Date: 12/10/2026
import csv
import random

print("Human Mission to Mars Account Setup System")

# Create a function to add a new Human Using inputs 

def add_human():
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        age = input("Enter your age: ")
        notes = input("Enter any notes about you: ")
        email = f"{first_name.lower()}.{last_name.lower()}@marsmission.com"
        my_info = [f"{first_name} {last_name}", email, age, pod_number, notes]

pods = ["Pod-A", "Pod-B", "Pod-C"]
pod_count = {"Pod-A": 0, "Pod-B": 0, "Pod-C": 0}

with open('Account.csv', 'r', newline='') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
                if len(row) >=4 and row[3] in pod_count:
                        pod_count[row[3]] += 1


available_pods = []

for pod in pods:
        if pod_count[pod] < 8:
                available_pods.append(pod)

if len(available_pods) == 0:
        print("All the living pods are full. Apply again later.")
        return()


pod_number = random.choice(available_pods)




with open('Account.csv', 'a',newline='') as file:
          csv_writer = csv.writer(file)
          csv.writer.writerow(['Name', 'Email', 'Age', 'Living Pod Number','Notes'])
          csv_writer.writerow(my_info)

# create a function to list all humans names and their information in a column format
account = [''
'[Name', 'Email', 'Age', 'Living Pod Number','Notes'],
['Jaleb Jackson','jaleb.jackson@marsmission.com', '25', 'Pod-001', 'First-time traveler']
['Domo Pacific','domo.pacific@marsmission.com', '30', 'Pod-002', 'Experienced astronaut']
['Cam Cameron','cam.cameron@marsmission.com', '28', 'Pod-003', 'New recruit']
['Jordie Mortie','jordie.mortie@marsmission.com', '35', 'Pod-004', 'Mission commander']

# Create a function to search for a Human by name and display their information



# Living pod search




# Display administration Population report 




# Delete Function




# Bonus Function 





