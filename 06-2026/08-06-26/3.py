'''
3.
=========================================
WEBSITE VISITOR TRACKING SYSTEM
=========================================

A website stores unique visitor IDs.

Menu:
1. Add Visitor
2. Remove Visitor
3. Check Visitor
4. Display All Visitors
5. Count Unique Visitors
6. Clear Visitor Data
7. Exit

Requirements:
- Use a set to store visitor IDs.
- Duplicate visitor IDs should not be stored.
- Use add(), remove(), and membership operations'''

website = set()

while True:

    print("1. Add Visitor")
    print("2. Remove Visitor")
    print("3. Check Visitor")
    print("4. Display All Visitors")
    print("5. Count Unique Visitors")
    print("6. Clear Visitor Data")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            visitor_id = int(input("Enter visitor ID to add: "))
            website.add(visitor_id)
            print("Visitor added successfully")

        case 2:
            visitor_id = int(input("Enter visitor ID to remove: "))
            if visitor_id in website:
                website.remove(visitor_id)
                print("Visitor removed successfully")
            else:
                print("Visitor not found")

        case 3:
            visitor_id = int(input("Enter visitor ID to check: "))

            if visitor_id in website:
                print("Visitor found")
            else:
                print("Visitor not found")

        case 4:
            print("All Visitors =", website)

        case 5:
            print("Total Unique Visitors =", len(website))

        case 6:
            website.clear()
            print("Visitor data cleared")

        case 7:
            print("Exiting Program")
            break

        case _:
            print("Invalid Choice")