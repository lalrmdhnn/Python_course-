import time

# 2d list

drinks = ['soda', 'water', 'milk']
food = ['pizza', 'burger', 'oats']
dessert = ['tiramisu', 'leker']

combine = [drinks, food, dessert]

combine.sort()
# the first index is the list of the combine then the second is the index inside the list
print(combine[0][1])

# microwave_details = [(10, 20), "10 Volts ", "450 watt"]
# location = {
#     "Jawa Barat": "Province",
#     "Bandung": "afs",
#     "Ujung Berung": "s f"
# }

# location.update({"Bandung": "Ujung Berung"})
# location.pop("Ujung Berung")
# print(location)
# location.clear()
# print(location)


# while True:
#     option = input("Pick which one (Details , Microwave, Done) :	")
#     lower_option = str.lower(option)


#     if lower_option == "done":
#         print("Bye Bye")

#         break

#     elif lower_option == "microwave":
#         user_time = int(input(f"Enter the amount of time (seconds) : "))
#         if user_time > 0:
#             print("Microwave Started : ")
#             for i in range(user_time, 0, -1):
#                 time.sleep(1)
#                 print(f"Time Remaining : {i} second")
#             print("Microwave done !!")
#         elif user_time == 0:
#             break
#         elif

#     else:
#         print("")


import time

while True:
    print("\nOptions: Details | Microwave | Done")
    option = input("Pick which one: ").lower()

    if option == "done":
        print("Bye Bye")
        break

    elif option == "show option":
        continue  # just loops and shows menu again

    elif option == "microwave":
        while True:
            user_input = input("Enter time in seconds OR type 'show option': ").lower()

            if user_input == "show option":
                break  # go back to main menu

            try:
                user_time = int(user_input)

                if user_time > 0:
                    print("Microwave Started:")
                    for i in range(user_time, 0, -1):
                        time.sleep(1)
                        print(f"Time Remaining: {i} second")
                    print("Microwave done!!")

                elif user_time == 0:
                    break

            except ValueError:
                print("Invalid input, try again.")

    elif option == "details":
        print("Some details here...")

    else:
        print("Invalid option. Type 'show option' to see choices.")