# CS 31 Python Programming
# Jaylynn Williams
# Williams Reality Sales Program
# Chapters 1-3 Project

print("CS 31 Python Programming")
print("Jaylynn Williams")
print()

print("=" * 60)
print("WELCOME TO WILLIAMS REALITY")
print("Where We Help You Find Your Dream Home!")
print("=" * 60)
print()

# Introduce the sales program
print("Jaylynn: Welcome to Williams Reality!")
print("We help turn your dream home into a reality.")
print()

# Ask if the customer wants to learn more
home_buy = input(
    "Would you like to learn more about Williams Reality? (y/n): "
)

if home_buy.lower() == "y":

    print()
    print("Jaylynn: Great! Let's find your dream home!")
    print()

    print("=" * 60)
    print("ABOUT WILLIAMS REALITY")
    print("=" * 60)

    # Creative description of the business
    print(
        "Jaylynn: At Williams Reality, we believe everyone "
        "deserves to live in their dream home.\n"
        "Whether you are looking for a beautiful prebuilt home, "
        "a luxury penthouse,\n"
        "a comfortable condo, or land to build your own home, "
        "we have something for you!\n"
        "\n"
        "Where the sky isn't even close to the limit!\n"
        "\n"
        "We offer furnished and unfurnished homes, "
        "custom construction,\n"
        "and a variety of financing options.\n"
        "\n"
        "Our team includes experienced construction professionals, "
        "home inspectors,\n"
        "and financial planners who help make sure your dream home "
        "fits your budget.\n"
        "\n"
        "If you can dream it, we can help you build it!"
    )

    print()
    print("Jaylynn: So what are you waiting for?")
    print("Let's make your dream home a reality!")
    print()

    print("-" * 60)

    # Ask if the customer wants to purchase
    purchase = input(
        "Would you like to make a purchase today? (y/n): "
    )

    if purchase.lower() == "y":

        print()
        print("Jaylynn: Welcome to the Williams Reality family!")
        print("Let's get started with your purchase.")
        print()

        # Collect customer information
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")

        email_address = input("Enter your email address: ")
        phone_number = input("Enter your phone number: ")

        print()
        print("=" * 60)
        print("WILLIAMS REALITY PROPERTY OPTIONS")
        print("=" * 60)

        # Display the property options and prices
        print("1. Prebuilt Home      $250,000.00")
        print("2. Custom Home        $400,000.00")
        print("3. Condo              $175,000.00")
        print("4. Penthouse          $600,000.00")
        print("5. Land               $100,000.00")

        print("=" * 60)
        print()

        # Ask what type of property the customer wants
        home_type = input(
            "What type of property would you like? "
            "(Prebuilt, Custom, Condo, Penthouse, Land): "
        )

        # Determine the price of the property
        if home_type.lower() == "prebuilt":

            price = 250000.00
            property_name = "Prebuilt Home"

            print()
            print("Jaylynn: Great choice!")
            print("We have beautiful prebuilt homes available.")

        elif home_type.lower() == "custom":

            price = 400000.00
            property_name = "Custom Home"

            print()
            print("Jaylynn: Amazing choice!")
            print("Let's bring your dream home to life!")

        elif home_type.lower() == "condo":

            price = 175000.00
            property_name = "Condo"

            print()
            print("Jaylynn: Wonderful choice!")
            print("Our condos offer comfort and convenience.")

        elif home_type.lower() == "penthouse":

            price = 600000.00
            property_name = "Penthouse"

            print()
            print("Jaylynn: Luxury living!")
            print("Our penthouses offer beautiful views.")

        elif home_type.lower() == "land":

            price = 100000.00
            property_name = "Land"

            print()
            print("Jaylynn: Excellent choice!")
            print("You can build your dream home from the ground up.")

        else:

            price = 0
            property_name = "Invalid Property"

            print()
            print("Sorry, that property option is not available.")

        # Continue only if the property selection is valid
        if price > 0:

            print()
            print("Property Selected:", property_name)

            # Ask about furnishing
            furnishing = input(
                "Would you like your property furnished? (y/n): "
            )

            if furnishing.lower() == "y":

                print("Jaylynn: Your furnishing preference has been noted.")

            else:

                print("Jaylynn: No furnishing requested.")

            print()

            # Tell the customer the price
            print(f"Price per property: ${price:,.2f}")
            print()

            # Ask how many properties they want
            purchase_amount = int(
                input("How many properties would you like to purchase? ")
            )

            # Calculate the subtotal
            subtotal = purchase_amount * price

            # Calculate 10% sales tax
            sales_tax = subtotal * 0.10

            # Calculate the total amount due
            total = subtotal + sales_tax

            print()
            print("Jaylynn: Your purchase has been calculated!")
            print()

            # Display the formatted receipt
            print("=" * 60)
            print("              WILLIAMS REALITY")
            print("             PURCHASE RECEIPT")
            print("=" * 60)

            print()
            print("CUSTOMER INFORMATION")
            print("-" * 60)

            print("Customer Name:", first_name, last_name)
            print("Email Address:", email_address)
            print("Phone Number:", phone_number)

            print()
            print("PROPERTY INFORMATION")
            print("-" * 60)

            print("Property Type:", property_name)
            print("Furnished:", furnishing.upper())
            print("Quantity Purchased:", purchase_amount)
            print(f"Price Per Property: ${price:,.2f}")

            print()
            print("PURCHASE SUMMARY")
            print("-" * 60)

            print(f"Subtotal:        ${subtotal:,.2f}")
            print(f"Sales Tax (10%): ${sales_tax:,.2f}")
            print("-" * 60)
            print(f"TOTAL AMOUNT DUE: ${total:,.2f}")

            print("=" * 60)

            print()
            print("Jaylynn: Thank you for choosing Williams Reality!")
            print("We appreciate your business.")
            print()
            print("Remember, if you can dream it,")
            print("we can help you make it a reality!")
            print()
            print("Have a wonderful day!")

    else:

        # Customer does not want to purchase
        print()
        print("Jaylynn: No problem!")
        print("Thank you for considering Williams Reality.")
        print("We hope to help you find your dream home someday!")
        print("Have a wonderful day!")

else:

    # Customer does not want to learn more
    print()
    print("Jaylynn: No problem!")
    print("Thank you for visiting Williams Reality.")
    print("Come back whenever you're ready to find your dream home!")
    print("Have a wonderful day!")
