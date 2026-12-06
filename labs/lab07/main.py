# Jaylynn Williams
# CS 31 Python Programing 


# Test the program to make sure it works 

import csv

# create a filename for our.csv file
filename = "trips.csv"

def write_trips(trips):
    with open(filename, "a",newline="") as file:
        writer = csv.writer(file)
        writer.writerows(trips)


def read_trips():
    trips = []
    with open(filename , newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            trips.append(row)
    return trips

def list_trips(trips):
     print("Distance\tGallons\tMPG")
     for i in range (0, len(trips)):
         trip = trips[i]
         print(str(trip[0])) + "\t\t" + str(trip[2])
         print()

         trips = read_trips()
         list_trips(trips)


def get_miles_driven():
    while (miles_driven := float(input("Enter miles driven:\t"))) <= 0:                    
        print("Entry must be greater than zero. Please try again.\n")       
    return miles_driven
          
def get_gallons_used():
    while (gallons_used := float(input("Enter gallons of gas:\t"))) <= 0:                    
        print("Entry must be greater than zero. Please try again.\n")
    return gallons_used
        
def main():
    # display a welcome message
    print("The Miles Per Gallon program")
    print()
    

    trips = read_trips()
    list_trips(trips)



more = "y"
while more.lower() == "y":
        miles_driven = get_miles_driven()
        gallons_used = get_gallons_used()
                                 
        mpg = round((miles_driven / gallons_used), 2)
        print(f"Miles Per Gallon:\t{mpg}")
        print()
 
       


        trip = []
        trip.append(miles_driven)
        trip.append(gallons_used)
        trip.append(mpg)
        # now append this entire row to my trips list 
        trips.append(trip)
        # be sure to write this row of data before accepting more data
        write_trips([trip])

        list_trips(trips)

        more = input("More entries? (y or n): ")
    
print("Bye!")

if __name__ == "__main__":
    main()
