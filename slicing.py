# SLICING

name = "hilal ramadhan"

first_name = name[0::3]

for i in range(len(name)):
  if name[i] == " ":
    starting = i + 1



last_name = name[starting:(len(name)): 2]
# reverse_name = name[::-1]
# print(first_name)
# print(last_name)
# print(reverse_name)

# website = "https://google.com"

# slice_obj = slice((website.find("//")+2), website.find("."))

# start = website.find("//")
# end = website.find(".")

# cut_start = website[:start]
# cut_end = website[end:]
# combine = cut_start + cut_end


# print(website[slice_obj])
# print(combine)

# sets

# utensils = {"fork", "spoon", "chopstick"}
# dishes = {"bowl", "plate", "cup", "spoon"}

# utensils.add("knife")
# utensils.remove("chopstick")
# utensils.update(dishes)
# print(utensils)

import function as func

func.reverse_words("I love python")