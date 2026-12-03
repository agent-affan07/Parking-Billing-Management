# PARKING FEE MANAGEMENT SYSTEM

# Function 1: Display Vehicle Menu
def display_menu():

    print("\n====== PARKING FEE MENU ======")

    print("1. Two Wheeler")
    print("2. Four Wheeler")
    print("3. Heavy Vehicle")


# Function 2: Calculate Parking Fee
def calculate_fee(hours, rate):

    fee = hours * rate

    return fee


# Main Program

total_collection = 0

while True:

    print("\n==============================")
    print("   PARKING FEE CALCULATOR")
    print("==============================")

    display_menu()

    choice = input("\nSelect vehicle type: ")

    # Select parking rate

    if choice == "1":

        vehicle = "Two Wheeler"
        rate = 10

    elif choice == "2":

        vehicle = "Four Wheeler"
        rate = 20

    elif choice == "3":

        vehicle = "Heavy Vehicle"
        rate = 40

    else:

        print("Invalid vehicle selection!")
        continue

    print("\nVehicle:", vehicle)
    print("Parking Rate: Rs.", rate, "per hour")

    # Enter parking hours

    hours = int(input("Enter parking hours: "))

    if hours <= 0:

        print("Invalid parking hours!")

    else:

        # Calculate parking fee

        fee = calculate_fee(hours, rate)

        # Update total collection

        total_collection = total_collection + fee

        # Display parking receipt

        print("\n====== PARKING RECEIPT ======")

        print("Vehicle Type:", vehicle)
        print("Parking Hours:", hours)
        print("Rate Per Hour: Rs.", rate)
        print("Total Parking Fee: Rs.", fee)

        print("=============================")

    # Ask for another vehicle

    another = input("\nCalculate another vehicle fee? (yes/no): ")

    if another.lower() == "no":

        break


# Final Summary

print("\n==============================")
print("       FINAL SUMMARY")
print("==============================")

print("Total Parking Collection: Rs.", total_collection)

print("Thank you for using our system!")

print("==============================")