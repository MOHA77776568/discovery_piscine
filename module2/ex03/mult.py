#!/usr/bin/env python3

ask_user_first_number = int(input("Enter the first number:"))
ask_user_second_number = int(input("Enter the second number:"))

print(ask_user_first_number,"*",ask_user_second_number,"=",ask_user_first_number*ask_user_second_number)

if ask_user_first_number*ask_user_second_number > 0 :
    print("The result is positive.")
elif ask_user_first_number*ask_user_second_number < 0 :
    print("The result is negative.")
else :
    print("The result is positive and negative.")


