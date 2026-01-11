#! /usr/bin/python3

# source: Linux Basics for Hackers
# first line must be SHEBANG

name="Bryant"
# there were extra spaces in here somewhere - deleted extra blank lines to fix

print("Greetings to " + name + " from Hackers-Arise!")

first_list=[1, 2, 3, 4, 5]

# echo first_list(0)
# print (first_list[4])
 
# for list_item in first_list[4]:
#   print (first_list[list_item - 1])

count = 0
while (count <= first_list[4] - 1):
	print (first_list[count])
	count +=1


