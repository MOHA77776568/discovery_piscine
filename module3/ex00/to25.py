#!/usr/bin/env python3

ask_number_from_user = int(input("Enter a number less than 25\n"))

if ask_number_from_user > 25 :
    print("Error")
else :
    while ask_number_from_user <= 25 :
        print ("Inside the loop, my variable is",ask_number_from_user)
        ask_number_from_user += 1 
