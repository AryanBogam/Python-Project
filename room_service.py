print("\nRoom Service Request:")

# Keep asking until the user enters a valid room number
while True:
    room_number = input("What is your room number? ").strip()
    if room_number.isdigit():
        break
    print("Invalid input. Please enter a number for the room number.")

items = input("What do you need? (e.g., extra towels, water): ")

print("\nSuccess: " + items + " will be brought to Room " + room_number + " in 10-15 minutes.")