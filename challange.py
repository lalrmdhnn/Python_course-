# password = str(input("Enter a password : "))
# min_length = len(password) >= 8
# digit = any(char.isdigit() for char in password)


# upper = False
# upper_case = password.upper()
# for i in range(len(password)):
#     if upper_case[i] == password[i] and password[i].isalpha():
#         upper = True
#         break
# if min_length and upper and digit:
#     print("Nice its a strong password")
# else:
#     print("Weak password Retry : ")

# # the function way

# def password_checker(password):
#     min_length = len(password) >= 12
#     caps = False
#     any_number = False
#     any_special = False

#     for char in password:

#         if not char.isalnum():
#             any_special = True
#         elif char.isdigit():
#             any_number = True
#         elif char.isupper():
#             caps = True

#     if min_length and caps and any_number and any_special:
#         print("Strong password")
#     else:
#         print("Weak password")


# password = input("Enter a password : ")
# password_checker(password)

words = input("enter a word : ")

# print(words)
# vowel = "aieou"
# counter = 0


# for char in words:
#     if char in vowel:
#         counter += 1

# print(counter)
character = 0
ucase = 0
lcase = 0
digit = 0
symbol = 0

words = input("Enter something: ")

for char in words:

    # letters
    if char.isalpha():
        character += 1

        if char.isupper():
            ucase += 1
        elif char.islower():
            lcase += 1

    # numbers
    elif char.isdigit():
        digit += 1

    # symbols
    else:
        symbol += 1

print("Letters:", character)
print("Uppercase:", ucase)
print("Lowercase:", lcase)
print("Digits:", digit)
print("Symbols:", symbol)

