# Tiny Life - Virtual Pet Game

def change_stat(stats, index, amount):
    stats[index] += amount

    if stats[index] > 100:
        stats[index] = 100

    if stats[index] < 0:
        stats[index] = 0


pet_name = input("Enter your pet name: ")

pet_info = ("Dog", "Virtual Pet")
stats = [50, 50, 50]

hunger = 0
happiness = 1
energy = 2

while True:
    print("\n===== TINY LIFE =====")
    print("1. Feed")
    print("2. Play")
    print("3. Sleep")
    print("4. Check Status")
    print("5. Exit")

    choice = input("Choose an action: ")

    if choice == "1":
        change_stat(stats, hunger, 20)
        change_stat(stats, happiness, 5)
        print(pet_name, "is eating!")

    elif choice == "2":
        change_stat(stats, happiness, 20)
        change_stat(stats, energy, -15)
        change_stat(stats, hunger, -10)
        print(pet_name, "is playing!")

    elif choice == "3":
        change_stat(stats, energy, 30)
        change_stat(stats, hunger, -5)
        print(pet_name, "is sleeping!")

    elif choice == "4":
        print("\nPet Name:", pet_name)
        print("Pet Type:", pet_info[0])
        print("Hunger:", stats[hunger])
        print("Happiness:", stats[happiness])
        print("Energy:", stats[energy])

        if stats[hunger] < 20:
            print(pet_name, "is hungry!")

        if stats[happiness] > 70:
            print(pet_name, "is happy!")

        if stats[energy] < 20:
            print(pet_name, "is sleepy!")

    elif choice == "5":
        print("Goodbye! Take care of", pet_name)
        break

    else:
        print("Invalid choice!")