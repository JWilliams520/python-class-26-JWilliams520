# Starting file for LAB 9
# Include your course number, student first and last name, and date in the comment header
# Jaylynn Williams
# Date: 2024-06-05
# CS 31 Lab 09


def main():
    print("**Account Validation Program**")
   
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()

    # validate email address -  myst contain @ and end in .com
  
    email_address = get_email_address()


    # Validate pphone number must contain 10 digits oonly - remove any space 
    
    phone_number = get_phone_number()

    first_name = get_first_name(full_name)
    print()   
    print(f"Hi {first_name}, thanks for creating an account.")
    print(f" Hi{first_name},thnks for creating an account.")
    print(f"We will text your confirmation code to this number:{phone_number}.have a great Day!!")             
    
def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password
        

def get_email_address():
    while True:
        email = input("Enter email address:        ").strip()
        at_index = email.find("@")
        dotcom_index = email.find(".com",)
        if at_index == -1 or dotcom_index == -1: # if either are not found
            print("Please enter a valid email address.")
        else:
            return email 
        
def get_phone_number():
    while True:
        phone_number = input("Enter phone number:        ").strip()
        for char in " -(.)-":
            phone_number = phone_number.replace(char,"") #remove all the bad Characters
        if len(phone_number) != 10 or  phone_number.isdigit() == False:
            print("Please enter a valid 10-digit phone number.")
        else:
            # if is passes, format as we would want to have it orted
            phone_number = phone_number[0:3] + "-" + phone_number[3:6] + "-" + phone_number[6:]
            return phone_number


        
        
if __name__ == "__main__":
    main()
