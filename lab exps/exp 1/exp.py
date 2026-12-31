def smart_home_agent(temperature, light, motion):

    if temperature > 30:
        print("AC turned ON")
    else:
        print("AC turned OFF")

    if light < 50 and motion == "yes":
        print("Lights turned ON")
    else:
        print("Lights turned OFF")

    if motion == "yes":
        print("Security system activated")
    else:
        print("No motion detected")


temperature = int(input("Enter temperature: "))
light = int(input("Enter light intensity: "))
motion = input("Is motion detected? (yes/no): ").lower()

smart_home_agent(temperature, light, motion)
