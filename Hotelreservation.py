def hotel_reservation():
    total_rooms = 20
    available_rooms = 20
    bookings = [] 

    print("Hotel Room Reservation System")
    print(f"Total rooms available: {available_rooms}\n")

    while available_rooms > 0:
        name = input("Enter customer name (or type 'stop' to end): ").strip()
        if name.lower() == 'stop':
            break

        try:
            rooms_wanted = int(input(f"Enter number of rooms {name} wants to reserve: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        if rooms_wanted <= 0:
            print("Number of rooms must be greater than 0.\n")
            continue

        if rooms_wanted <= available_rooms:
            available_rooms -= rooms_wanted
            bookings.append((name, rooms_wanted))
            print(f"Booking successful for {name}! Rooms booked: {rooms_wanted}")
            print(f"Remaining rooms: {available_rooms}\n")
        else:
            print(f"Booking failed for {name}. Only {available_rooms} room(s) left.\n")

        if available_rooms == 0:
            print("No more rooms available. Reservation closed.\n")
            break

    # Summary
    total_booked = total_rooms - available_rooms
    print("\n=== Reservation Summary ===")
    for name, rooms in bookings:
        print(f"{name}: {rooms} room(s)")
    print(f"\nTotal rooms booked: {total_booked}")
    print(f"Rooms remaining: {available_rooms}")

if __name__ == "__main__":
    hotel_reservation()