#!/usr/bin/env python3

import sys
if len(sys.argv) == 2 :  
    request_user_to_enter_aword = input("What was the parameter? ")
    if sys.argv[1] == request_user_to_enter_aword :
        print("Good job!")
    else :
        print("Nope, sorry...")

else :
    print("none")
