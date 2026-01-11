#!/usr/bin/python3

# source: Linux Basics for Hackers

# basic if..then... elif... else block to check user ID - error: userid not defined

# prompt user for INT input 

userid = int(input("Enter your userid and press ENTER: "))

# if userid = 0:  <-- must be ==

if userid == 0:
	print("You are the root user")
elif userid < 0:
	print("userid must be >= 0")	
else:	
	print("You are NOT the root user")
 
