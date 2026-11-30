
# BUS TICKET RESERVATION SYSTEM

# CLASS 1: BUS DETAILS

class Bus:

    def __init__(self, bus_no, source, destination, seats, fare):
        self.bus_no = bus_no
        self.source = source
        self.destination = destination
        self.seats = seats
        self.fare = fare

    # Display available bus details
    def display_bus(self):

        print("\nBus Number:", self.bus_no)
        print("Source:", self.source)
        print("Destination:", self.destination)
        print("Available Seats:", self.seats)
        print("Ticket Fare: Rs.", self.fare)


# CLASS 2: TICKET RESERVATION

class Reservation:

    # Book ticket
    def book_ticket(self, bus):

        name = input("Enter Passenger Name: ")

        try:
            seats = int(input("Enter Number of Seats: "))

            if seats <= 0:
                print("Please enter a valid number of seats.")
                return

            if seats > bus.seats:
                print("Sorry! Seats Not Available.")
                return

            # Calculate total ticket fare
            total_fare = seats * bus.fare

            # INNOVATIVE FEATURE 1: GROUP DISCOUNT

            discount = 0

            if seats >= 5:
                discount = total_fare * 0.10

            elif seats >= 3:
                discount = total_fare * 0.05

            final_fare = total_fare - discount

            # INNOVATIVE FEATURE 2: TRAVEL BUDGET ALERT

            budget = float(input("Enter Your Travel Budget: Rs."))

            if budget < final_fare:

                print("\n========== TRAVEL BUDGET ALERT ==========")
                print("Your budget is insufficient.")
                print("Your Budget: Rs.", budget)
                print("Required Amount: Rs.", final_fare)
                print("Please increase your travel budget.")
                print("=========================================")

                return

            # Update available seats
            bus.seats = bus.seats - seats

            # Display ticket details
            print("\n====== TICKET BOOKED SUCCESSFULLY ======")

            print("Passenger Name:", name)
            print("Bus Number:", bus.bus_no)
            print("Source:", bus.source)
            print("Destination:", bus.destination)
            print("Number of Seats:", seats)
            print("Original Fare: Rs.", total_fare)
            print("Group Discount: Rs.", discount)
            print("Final Ticket Fare: Rs.", final_fare)
            print("Remaining Seats:", bus.seats)

            print("========================================")

        except ValueError:
            print("Please enter valid numerical values.")


# CLASS 3: BUS RESERVATION SYSTEM

class BusReservationSystem:

    def __init__(self):

        self.buses = [
            Bus(101, "Guntur", "Hyderabad", 40, 500),
            Bus(102, "Guntur", "Vijayawada", 35, 200),
            Bus(103, "Guntur", "Bangalore", 30, 800)
        ]

        self.reservation = Reservation()

    # Display all buses
    def display_buses(self):

        print("\n========== AVAILABLE BUSES ==========")

        for bus in self.buses:
            bus.display_bus()

        print("======================================")

    # Select bus and book ticket
    def book_ticket(self):

        self.display_buses()

        try:
            bus_no = int(input("\nEnter Bus Number: "))

            for bus in self.buses:

                if bus.bus_no == bus_no:

                    self.reservation.book_ticket(bus)
                    return

            print("Invalid Bus Number!")

        except ValueError:
            print("Please enter a valid bus number.")

    # Main menu
    def main_menu(self):

        while True:

            print("\n======================================")
            print("      BUS TICKET RESERVATION SYSTEM")
            print("======================================")

            print("1. Display Available Buses")
            print("2. Book Ticket")
            print("3. Exit")

            print("======================================")

            choice = input("Enter Your Choice: ")

            if choice == "1":

                self.display_buses()

            elif choice == "2":

                self.book_ticket()

            elif choice == "3":

                print("\nThank You for Using Our System!")
                break

            else:

                print("Invalid Choice! Please Try Again.")


# CREATE OBJECT AND RUN PROGRAM

system = BusReservationSystem()

system.main_menu()
