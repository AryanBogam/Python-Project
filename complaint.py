print("\nFile a Complaint:")

# Keep asking until the user enters a valid room number
while True:
    room_number = input("What is your room number? ").strip()
    if room_number.isdigit():
        break
    print("Invalid input. Please enter a number for the room number.")

complaint = input("Please describe the issue: ")

print("\nFixed: Maintenance sent to Room " + room_number + " to fix: " + complaint + ".")