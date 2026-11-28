# Sub-problem 1.1: Display Welcome Banner
def show_welcome():
    print("==============================================")
    print(" LAKESIDE RESORT CUSTOMER CARE ")
    print("==============================================")
    print("Hello! Thank you for contacting customer support.")

# Sub-problem 2.1: Menu Display & Choice Capture
def get_menu_choice():
    print("\n----------------------------------------------")
    print("How can we help you today?")
    print("1. WiFi Password & Internet Issues")
    print("2. Request Room Service / Extra Towels")
    print("3. File a Complaint")
    print("4. Talk to a Live Human Agent")
    print("5. Exit & Close Chat")
    print("==============================================")
    return input("Please enter a number (1-5): ")

# Sub-problem 2.2: WiFi Assistance Handler
def handle_wifi():
    print("\nWiFi Information:")
    print("• Network Name: Lakeview_Guest_WiFi")
    print("• Password: HappyLake2026")
    print("\nTip: If it fails, try turning your device's WiFi off and on.")

# Sub-problem 2.3: Room Service Handler
def handle_room_service():
    print("\nRoom Service Request:")

    # Keep asking until the user enters a valid room number
    while True:
        room_number = input("What is your room number? ").strip()
        if room_number.isdigit():
            break
        print("Invalid input. Please enter a number for the room number.")

    items = input("What do you need? (e.g., extra towels, water): ")
    print("\nSuccess: " + items + " will be brought to Room " + room_number + " in 10-15 minutes.")

# Sub-problem 2.4: Complaint Registration Handler
def handle_complaint():
    print("\nFile a Complaint:")

    # Keep asking until the user enters a valid number
    while True:
        room_number = input("What is your room number? ").strip()
        if room_number.isdigit():
            break
        print("Invalid input. Please enter a number for the room number.")

    complaint = input("Please describe the issue: ")
    print("\nFixed: Maintenance sent to Room " + room_number + " to fix: " + complaint + ".")

# Sub-problem 2.5: Live Agent Escalation Handler
def handle_live_agent():
    print("\n Connecting to Live Agent...")
    print(" [System] All agents are busy. Please call us directly at 1-800-LAKE-HELP.")

# Sub-problem 3.1: Feedback Prompt & Rating Evaluation
def collect_feedback():
    print("\n" + "=" * 46)
    print(" CHAT FEEDBACK ")
    print("=" * 46)
    rating = input("How would you rate your support today? (Enter 1, 2, 3, 4, or 5): ")

    if rating == "4" or rating == "5":
        print("\nThank you! You gave us a high rating.")
        print("We are happy we could help you out!")
    elif rating == "1" or rating == "2" or rating == "3":
        print("\nThank you for the feedback.")
        print("We will work hard to make your next experience better.")
    else:
        print("\nThat was not a valid star option, but we still appreciate your time!")

# Sub-problem 3.2: Program Exit Message
def show_farewell():
    print("\nEnjoy the rest of your stay at Lakeside Resort!")

# --- Main Controller (Combines all sub-problems) ---
def main():
    show_welcome()
    keep_running = "yes"  # Sub-problem 1.2: Initialize Loop Control State

    while keep_running == "yes":
        choice = get_menu_choice()

        if choice == "1":
            handle_wifi()
        elif choice == "2":
            handle_room_service()
        elif choice == "3":
            handle_complaint()
        elif choice == "4":
            handle_live_agent()
        elif choice == "5":
            # Sub-problem 2.6: Session Exit Handler
            print("\nThank you for using our customer care service!")
            keep_running = "no"
        else:
            # Sub-problem 2.7: Invalid Menu Input Handler
            print("\n❌ Invalid option. Please select a number from 1 to 5.")

    collect_feedback()
    show_farewell()

# Run the program
main()