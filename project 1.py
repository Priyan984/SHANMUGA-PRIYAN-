
# Bus_name = "Chennai Express"
bus_number = "TN01AB1234"
source = "Chennai"
destination = "Coimbatore"
fare = 500

# Seat Availability
total_seats = 10
bookings = {}
US RESERVATION SYSTEM

# Bus Details
b
def display_bus_details():
    print("BUS DETAILS")
    print("Bus Name:", bus_name)
    print("Bus Number:", bus_number)
    print("Source:", source)
    print("Destination:", destination)
    print("Ticket Fare: Rs.", fare)
    print("Total Seats:", total_seats)

def display_seats():
    print("SEAT AVAILABILITY")
    for seat in range(1, total_seats + 1):
        if seat in bookings:
            print("Seat", seat, "Booked")
        else:
            print("Seat", seat, "Available")

def book_ticket():
    display_seats()

    name = input("Enter Passenger Name: ")
    age = input("Enter Passenger Age: ")
    phone = input("Enter Phone Number: ")

    try:
        seat = int(input("Enter Seat Number: "))
    except ValueError:
        print("Please enter a valid seat number!")
        return

    if seat < 1 or seat > total_seats:
        print("Invalid seat number!")
    elif seat in bookings:
        print("Sorry! This seat is already booked.")
    else:
        bookings[seat] = {
            "name": name,
            "age": age,
            "phone": phone,
            "fare": fare
        }

        print("Ticket Booked Successfully!")
        print("Passenger Name:", name)
        print("Seat Number:", seat)
        print("Ticket Fare: Rs.", fare)

def cancel_ticket():
    try:
        seat = int(input("Enter Seat Number to Cancel: "))
    except ValueError:
        print("Please enter a valid seat number!")
        return

    if seat in bookings:
        del bookings[seat]
        print("Ticket Cancelled Successfully!")
    else:
        print("Seat is not booked!")

def display_booking_details():
    print("BOOKING DETAILS")

    if not bookings:
        print("No bookings available.")
    else:
        for seat, details in bookings.items():
            print("Passenger Name:", details["name"])
            print("Age:", details["age"])
            print("Phone:", details["phone"])
            print("Seat Number:", seat)
            print("Ticket Fare: Rs.", details["fare"])

# Main Program
while True:
    print("BUS RESERVATION SYSTEM")
    print("1. Display Bus Details")
    print("2. Display Available Seats")
    print("3. Book Ticket")
    print("4. Cancel Ticket")
    print("5. Display Booking Details")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        display_bus_details()

    elif choice == "2":
        display_seats()

    elif choice == "3":
        book_ticket()

    elif choice == "4":
        cancel_ticket()

    elif choice == "5":
        display_booking_details()

    elif choice == "6":
        print("Thank You! Visit Again.")
        break

    else:
        print("Invalid Choice! Try Again.")
        
