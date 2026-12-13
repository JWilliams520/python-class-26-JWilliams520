print("CS 31 Python Programing") 
print("Jaylynn Williams")
print()

# introduction to program
print("Jaylynn: Welcome to Williams Reality Where we help you find your dream home")
home_buy = input("Are you looking to purchase your dream? ( y/n):")

# User makes decison to buy a home or not
if home_buy.lower() == "y":
    print("Great! Let's find your dream home.")
else:
    print("Okay, then stay where you are I guess... Have the day you deserve")
    quit()

print("*" * 20)

# Pitch of project
print("Jaylynn: Amazing we would love to help you with your home buying purchase.We offer a variety of options to choose from here a williams reality." \
" Where the sky isnt even close to the limit.You can purchase a Prebuilt home with  and without out funishing and we will find one to 100% match the home  you dream " \
"about when you lay your head down at night.We could also bring your dream home to life as well you you can dream it we can build it for you are team is made up " \
"of some of the graetest construction professionals with a home inspector and a finacial tracker to ensure things are built effectively and within your budget and still safe "
"and to standard code and if a home is not what you are looking for then we also offer a penthouse and condo options as well as a variety of land options to build your dream home on. " \
"We also offer a variety of financing options to help you get the home of your dreams. ")
print()
print("Jaylynn: With that bing said we would love to help you find your dream home and make it a reality. We have a variety of options to choose from and we are confident that we can find the perfect home for you. ")
print()
print("Jaylynn:So what are you waiting for? Let's get started on finding your dream home today!")
print("-"* 40)
# Ask if they would like to purchase
purchase = input("Jaylynn: Would you join the Williams Reality family and let us help you find your dream home? (y/n):")
if purchase.lower() == "y":
    print("Jaylynn: Great! Let's get started on finding your dream home.")
    email_address = input("Jaylynn: Please enter your email address so we can send you more information about your dream home: ")
    phone_number = input("Jaylynn: Please enter your phone number so we can contact you about your dream home: ")
    home_type = input("Jaylynn: What type of home are you looking for? (Prebuilt, Custom, Condo, Penthouse, Land): ")
    funishing = input("Jaylynn: Would you like your home to be furnished or unfurnished? (y/n): ")
    purchase_amount = input("What is the amount of items you are purchasing? (Please enter a number): ")
    if home_type.lower() == "prebuilt":
        print("Jaylynn: Great! We have a variety of prebuilt homes to choose from. We will send you more information about our prebuilt homes to your email address.")
    elif home_type.lower() == "custom":
        print("Jaylynn: Great! We have a variety of custom homes to choose from. We will send you more information about our custom homes to your email address.")
    elif home_type.lower() == "condo":
        print("Jaylynn: Great! We have a variety of condos to choose from. We will send you more information about our condos to your email address.")
    elif home_type.lower() == "penthouse":
        print("Jaylynn: Great! We have a variety of penthouses to choose from. We will send you more information about our penthouses to your email address.")
    elif home_type.lower() == "land":
        print("Jaylynn: Great! We have a variety of land options to choose from. We will send you more information about our land options to your email address.")  


else:
    print("Okay than be that way i guess.You'll come back they always do when you get diappointed in the work of others and you realize that we are the best in the business and we will find your dream home for you.")
    quit()
