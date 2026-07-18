import os

type = str(input("Path or File name : ")).lower()

if type == "path":
    path = str(input("enter path of file : "))

    if os.path.isfile(path):
        print("valid path")
        with open(path,"a") as file:
            writing = str(input("Write anything you want (DONE to stop) : "))
            while writing != "DONE":
                file.write(writing + "\n")
                writing = str(input())
    else:
        print("invalid path")
        print("make sure path is correct !")
elif type == "file":
    path = str(input("enter path of file : "))

    if os.path.isfile(path):
        print("valid path")
        with open(path, "a") as file:
            writing = str(input("Write anything you want (DONE to stop) : "))
            while writing != "DONE":
                file.write(writing + "\n")
                writing = str(input())
    else:
        print("invalid path")
        print("make sure path is correct !")



