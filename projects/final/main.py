#CS 31 Python Programming Final Project
# Jaylynn Williams 
# Date: 12/10/2026
import csv
import random
import string 

# Create the CSV file if it does not already exist
with open("Account.csv", "a+", newline="") as file:
    file.seek(0)

    if file.read() == "":
        csv_writer = csv.writer(file)

        csv_writer.writerow([
            "First Name",
            "Last Name",
            "ID Number",
            "Email",
            "Password",
            "Age",
            "Living Pod Number",
            "Notes"
        ])


print("Human Mission to Mars Account Setup System")


# Create a function to add a new human
def add_human():

    first_name = input("Enter your first name: ").strip()
    last_name = input("Enter your last name: ").strip()

    # Make sure names are not empty
    if first_name == "" or last_name == "":
        print("First and last names cannot be empty.")
        return

    # Make sure age contains only numbers
    while True:

        age = input("Enter your age: ")

        if age.isdigit():
            age = int(age)

            if age >= 0 and age <= 120:
                break

        print("Invalid age. Please enter a number between 0 and 120.")

    notes = input("Enter any notes about you: ")

    # Generate a random ID number
    id_number = random.randint(1000, 9999)

    # Read existing ID numbers
    existing_ids = []

    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)
        next(csv_reader, None)

        for row in csv_reader:

            if len(row) >= 8:
                existing_ids.append(int(row[2]))

    # Make sure two humans do not have the same ID
    while id_number in existing_ids:

        id_number = random.randint(1000, 9999)

    # Generate an email address
    email = f"{first_name.lower()}.{last_name.lower()}.{id_number}@marsmission.com"

    # Generate a secure password
    password = (
        random.choice(string.ascii_uppercase) +
        random.choice(string.ascii_lowercase) +
        random.choice(string.digits) +
        random.choice(string.punctuation) +
        ''.join(
            random.choices(
                string.ascii_letters +
                string.digits +
                string.punctuation,
                k=8
            )
        )
    )

    # Create living pods
    pods = ["Pod-A", "Pod-B", "Pod-C"]

    pod_count = {
        "Pod-A": 0,
        "Pod-B": 0,
        "Pod-C": 0
    }

    used_rooms = []

    # Count humans already living in each pod
    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)
        next(csv_reader, None)

        for row in csv_reader:

            if len(row) >= 8:

                used_rooms.append(row[6])

                for pod in pods:

                    if row[6] == pod or row[6].startswith(pod + "-"):

                        pod_count[pod] += 1

    # Find available living pods
    available_pods = []

    for pod in pods:

        if pod_count[pod] < 8:

            available_pods.append(pod)

    # Check if all living pods are full
    if len(available_pods) == 0:

        print("All living pods are full. Apply again later.")
        return

    # Randomly select an available pod
    pod = random.choice(available_pods)

    # Find an available room number
    room_number = 1

    pod_number = f"{pod}-{room_number:02d}"

    while pod_number in used_rooms:

        room_number += 1

        pod_number = f"{pod}-{room_number:02d}"

    # Save the new human account
    my_info = [
        first_name,
        last_name,
        id_number,
        email,
        password,
        age,
        pod_number,
        notes
    ]

    with open("Account.csv", "a", newline="") as file:

        csv_writer = csv.writer(file)

        csv_writer.writerow(my_info)

    # Display the new account
    print()
    print("=" * 100)
    print("Mars Mission Human Account")
    print("=" * 100)

    print("Name:", first_name, last_name)
    print("Email:", email)
    print("Password:", password)
    print("ID Number:", id_number)
    print("Age:", age)
    print("Living Pod:", pod_number)
    print("Notes:", notes)

    print()
    print("Account Made Successfully!")
    print("=" * 100)


# Create ten sample humans for the project
def create_sample_humans():

    sample_humans = [
        ["Jaleb", "Jackson", 25, "First-time traveler"],
        ["Domo", "Pacific", 30, "Experienced astronaut"],
        ["Cam", "Cameron", 28, "New recruit"],
        ["Jordie", "Mortie", 35, "Mission commander"],
        ["Mojo", "Jojo", 24, "Navigation specialist"],
        ["Lida", "Bota", 17, "Science student"],
        ["Chippy", "Mippy", 19, "Passenger"],
        ["Emerald", "Greed", 20, "Botanist"],
        ["Golden", "Anchor", 18, "New recruit"],
        ["Passionate", "Fruit", 21, "Engineer"]
    ]

    # Check whether accounts already exist
    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)
        next(csv_reader, None)

        existing_humans = []

        for row in csv_reader:

            if len(row) >= 8:
                existing_humans.append(row)

    # Only create sample humans when the CSV is empty
    if len(existing_humans) == 0:

        sample_records = []

        for i in range(len(sample_humans)):

            first_name = sample_humans[i][0]
            last_name = sample_humans[i][1]
            age = sample_humans[i][2]
            notes = sample_humans[i][3]

            id_number = 1000 + i

            email = f"{first_name.lower()}.{last_name.lower()}.{id_number}@marsmission.com"

            password = (
                random.choice(string.ascii_uppercase) +
                random.choice(string.ascii_lowercase) +
                random.choice(string.digits) +
                random.choice(string.punctuation) +
                ''.join(
                    random.choices(
                        string.ascii_letters +
                        string.digits +
                        string.punctuation,
                        k=8
                    )
                )
            )

            # Assign sample humans to available rooms
            if i < 8:
                pod_number = f"Pod-A-{i + 1:02d}"
            else:
                pod_number = f"Pod-B-{i - 7:02d}"

            sample_records.append([
                first_name,
                last_name,
                id_number,
                email,
                password,
                age,
                pod_number,
                notes
            ])

        with open("Account.csv", "a", newline="") as file:

            csv_writer = csv.writer(file)

            csv_writer.writerows(sample_records)


# Display all human accounts
def display_humans():

    print()
    print("=" * 110)
    print("Mars Mission Human Population")
    print("=" * 110)

    print(
        f"{'ID Number':<12}"
        f"{'First Name':<18}"
        f"{'Last Name':<18}"
        f"{'Age':<8}"
        f"{'Living Pod':<18}"
        f"{'Notes':<20}"
    )

    print("=" * 110)

    count = 0

    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)

        next(csv_reader, None)

        for info in csv_reader:

            if len(info) >= 8:

                print(
                    f"{info[2]:<12}"
                    f"{info[0]:<18}"
                    f"{info[1]:<18}"
                    f"{info[5]:<8}"
                    f"{info[6]:<18}"
                    f"{info[7]:<20}"
                )

                count += 1

    print("=" * 110)

    print(f"Total Humans: {count}")


# Search for a human by last name
def find_by_name():

    last_name = input(
        "Enter the human's last name: "
    ).strip()

    found_match = False

    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)

        next(csv_reader, None)

        for info in csv_reader:

            if len(info) >= 8:

                if info[1].lower() == last_name.lower():

                    found_match = True

                    print()
                    print("=" * 60)
                    print("Human Found!")
                    print("=" * 60)

                    print("First Name:", info[0])
                    print("Last Name:", info[1])
                    print("ID Number:", info[2])
                    print("Email:", info[3])
                    print("Age:", info[5])
                    print("Living Pod:", info[6])
                    print("Notes:", info[7])

                    print("=" * 60)

    if found_match == False:

        print(f"No humans found with last name {last_name}.")


# Search for humans by living pod
def find_by_pod():

    pods = ["Pod-A", "Pod-B", "Pod-C"]

    print()
    print("=" * 60)
    print("Mars Mission Living Pod Report")
    print("=" * 60)

    total_humans = 0

    for pod in pods:

        count = 0

        with open("Account.csv", "r", newline="") as file:

            csv_reader = csv.reader(file)

            next(csv_reader, None)

            for info in csv_reader:

                if len(info) >= 8:

                    if info[6] == pod or info[6].startswith(pod + "-"):

                        count += 1

        available = 8 - count

        total_humans += count

        print()
        print("Living Pod:", pod)
        print("Humans Assigned:", count)
        print("Available Spaces:", available)
        print("-" * 60)

    print("Total Humans:", total_humans)
    print("Total Available Spaces:", 24 - total_humans)

    print("=" * 60)


# Administrator population report
def admin_pop_report():

    admin_password = "Mars123!"

    password = input("Enter Administrator Password: ")

    if password == admin_password:

        print()
        print("=" * 110)
        print("Administrator Human Population Report")
        print("=" * 110)

        print(
            f"{'ID Number':<12}"
            f"{'First Name':<18}"
            f"{'Last Name':<18}"
            f"{'Email':<45}"
            f"{'Password':<20}"
        )

        print("=" * 110)

        count = 0

        with open("Account.csv", "r", newline="") as file:

            csv_reader = csv.reader(file)

            next(csv_reader, None)

            for info in csv_reader:

                if len(info) >= 8:

                    print(
                        f"{info[2]:<12}"
                        f"{info[0]:<18}"
                        f"{info[1]:<18}"
                        f"{info[3]:<45}"
                        f"{info[4]:<20}"
                    )

                    count += 1

        print("=" * 110)
        print("Total Humans:", count)

    else:

        print("Incorrect Administrator Password. Access Denied.")


# Delete a human by ID number
def delete_human():

    id_number = input(
        "Enter the ID number of the human you want to delete: "
    ).strip()

    humans = []

    found_match = False

    # Read the existing accounts
    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)

        header = next(csv_reader, None)

        for info in csv_reader:

            if len(info) >= 8:

                if info[2] == id_number:

                    found_match = True

                    print()
                    print(
                        "Human Found:",
                        info[0],
                        info[1]
                    )

                humans.append(info)

    if found_match == True:

        confirm = input(
            "Are you sure you want to delete this human? (y/n): "
        )

        if confirm.lower() == "yes" or confirm.lower() == "y":

            remaining_humans = []

            for info in humans:

                if info[2] != id_number:

                    remaining_humans.append(info)

            with open("Account.csv", "w", newline="") as file:

                csv_writer = csv.writer(file)

                if header is not None:
                    csv_writer.writerow(header)

                csv_writer.writerows(remaining_humans)

            print("Human Deleted Successfully!")

        else:

            print("Deletion Cancelled.")

    else:

        print("No human found with that ID number.")


# Bonus function: Alien Abduction
def alien_abduction():

    humans = []

    # Read all human accounts
    with open("Account.csv", "r", newline="") as file:

        csv_reader = csv.reader(file)

        header = next(csv_reader, None)

        for info in csv_reader:

            if len(info) >= 8:

                humans.append(info)

    if len(humans) == 0:

        print("No humans available for alien abduction.")
        return

    # Only select humans who have not already been abducted
    available_humans = []

    for info in humans:

        if "ABDUCTED" not in info[7].upper():

            available_humans.append(info)

    if len(available_humans) == 0:

        print("All humans have already been abducted.")
        return

    # Randomly select a human
    abducted_human = random.choice(available_humans)

    # Update the human's notes
    abducted_human[7] = abducted_human[7] + " - ABDUCTED"

    # Save the updated information
    with open("Account.csv", "w", newline="") as file:

        csv_writer = csv.writer(file)

        if header is not None:
            csv_writer.writerow(header)

        csv_writer.writerows(humans)

    print()
    print("=" * 60)
    print("ALIEN ABDUCTION ALERT!")
    print("=" * 60)

    print(
        "Human Abducted:",
        abducted_human[0],
        abducted_human[1]
    )

    print("ID Number:", abducted_human[2])
    print("Living Pod:", abducted_human[6])
    print("Status: ABDUCTED")

    print("=" * 60)


# Display the main menu
def main_menu():

    while True:

        print()
        print("=" * 60)
        print("Human Mission To Mars")
        print("Account Setup System")
        print("=" * 60)

        print("1. Add Human")
        print("2. Display All Humans")
        print("3. Find Human by Last Name")
        print("4. Find Human by Living Pod")
        print("5. Administrator Report")
        print("6. Delete Human")
        print("7. Alien Abduction")
        print("8. Exit")

        print("=" * 60)

        choice = input("Enter your choice (1-8): ")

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

            print()
            print("Thank you for using my Mars Mission Setup System!")
            break

        else:

            print("Invalid Choice. Please enter a number from 1-8.")


# Start the program
def main():

    create_sample_humans()

    main_menu()


main()