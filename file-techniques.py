# import os
#
# path = "/home/hydro/Downloads/calculus HW1.pdf"
#
# if os.path.exists(path):
#     print("location exist")
#     if os.path.isfile(path):
#         print("path is a file")
#     elif os.path.isdir(path):
#         print("path is a directory")
# else:
#     print("location doesnt exist")
#

# reading a file
# path = str(input("enter file name or path (diff current wd) : "))
# try:
#     #with open("", "r", "w","a")
#     with open(path) as file:
#         print(file.read())
# except FileNotFoundError as CantFind:
#     print("make sure right path and no typo")

# copying a file
#
# import shutil
#
# shutil.copyfile("file-test.txt", "copy.txt") #src,dest

