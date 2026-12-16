#!/usr/bin/env python3

request_number_from_user = float(input("Give me a number:"))

if request_number_from_user.is_integer():
    print("This number is an integer.")
else :
    print ("This number is a decimal.")        
