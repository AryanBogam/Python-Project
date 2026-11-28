print("\n" + "=" * 46)
print("CHAT FEEDBACK")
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