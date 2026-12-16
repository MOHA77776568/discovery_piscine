#!/usr/bin/env python3

request_number_from_user = int(input(""))

if request_number_from_user < 0 :
    print("This number is negative.")

elif request_number_from_user == 0 : 
    print ("This number is both positive and negative.")

else :
    print("This number is positive.")
