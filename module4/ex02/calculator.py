#!/usr/bin/env python3

request_first_number_from_user =  float(input("Give me the first number: "))
request_second_number_from_user = float(input("Give me the sencond number: "))
print("Thank you!")

print(f"{request_first_number_from_user} + {request_second_number_from_user} = {request_first_number_from_user +  request_second_number_from_user}") 

print(f"{request_first_number_from_user} - {request_second_number_from_user} = {request_first_number_from_user  -  request_second_number_from_user}")

if request_second_number_from_user != 0 :
    print(f"{request_first_number_from_user} / {request_second_number_from_user} = {request_first_number_from_user /  request_second_number_from_user}")
else :
    print()
print(f"{request_first_number_from_user} * {request_second_number_from_user} = {request_first_number_from_user *  request_second_number_from_user}")
