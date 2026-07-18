# import random
# import os


# path = "D:\\test.txt"

# if os.path.exists(path):
#     print('exist')
#     if os.path.isfile(path):
#         print('that is a file ')

# else:
#     print('dont exist ')


# # reading a file
# try:
#     with open(path) as file:
#         print(file.read())
# except FileNotFoundError:
#     print('file not found')


# writing a file

# users = input("enter anything inside the file ")
# with open('writingfile.txt', 'w') as file:
#     file.write(users)

# print("Enter text (type 'DONE' on a new line to finish):")

# lines = []

# while True:
#     line = input()
#     if line == "DONE":
#         break
#     lines.append(line)

# with open("writingfile.txt", "w") as file:
#     file.write("\n".join(lines))

# print("Enter text (type DONE to finish):")

# line_count = 0

# with open("challenge.txt", "w") as file:
#     while True:
#         line = input()
#         if line == "DONE":
#             break
#         file.write(line + "\n")
#         line_count += 1

# print(f"Total lines written: {line_count}")

# import os
# from datetime import datetime

# print("Write your journal entry (type DONE to finish):")

# with open("journal.txt", "a") as file:
#     file.write("\n--- New Entry ---\n")
#     file.write(datetime.now().strftime("%d-%m-%Y %H:%M:%S") + "\n")

#     while True:
#         line = input().upper()
#         if line == "DONE":
#             break
#         file.write(line + "\n")

# print("Journal entry saved!")


# copying file

# file = r"journal.txt"
# destination = r"D:\moving.txt"

# try:
#     if os.path.exists(destination):
#         print('already a file there')

#     else:
#         os.replace(file, destination)
#         print('file succesful moved ')
# except:
#     if FileNotFoundError:

#         print(file + " not found")

# deleting a file

#handling error (try except)

# try:
#     os.remove(r"journal.txt")
# except FileNotFoundError:
#     print("File doesnt exist ")


name = "michaeljackson"

print(name[::-2])

