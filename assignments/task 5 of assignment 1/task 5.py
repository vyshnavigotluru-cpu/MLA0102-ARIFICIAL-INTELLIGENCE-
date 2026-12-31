
# Intelligent Hospital Delivery Agent

print("HOSPITAL DELIVERY AGENT")

# Initial state
location = "Storage Room"
destination = "Ward 5"
battery = 80

print("\nInitial Location:", location)
print("Destination:", destination)
print("Battery:", battery, "%")

# Available actions
print("\nAvailable Actions:")
print("1. Move Forward")
print("2. Turn Left")
print("3. Turn Right")
print("4. Deliver Package")

# Delivery process
while location != destination:

    print("\nCurrent Location:", location)
    print("1. Move to Corridor")
    print("2. Obstacle Detected")
    print("3. Elevator Uncertain")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        location = "Corridor"
        battery -= 10
        print("Moving to Corridor...")

        print("Moving towards Ward 5...")
        location = destination

    elif choice == "2":
        print("Obstacle detected!")
        print("Finding an alternative safe route...")
        location = destination
        battery -= 15

    elif choice == "3":
        print("Elevator status is uncertain.")
        print("Waiting for confirmation...")
        print("Safe route selected.")
        location = destination
        battery -= 10

    else:
        print("Invalid choice. Try again.")

# Goal test
if location == destination:
    print("\nPackage delivered successfully!")
    print("Final Location:", location)
    print("Remaining Battery:", battery, "%")

print("Delivery Task Completed.")
