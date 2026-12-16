#!/usr/bin/env python3

import sys, re  


Number=0

if (len(sys.argv) != 3) or (sys.argv[1] == "") :
    print("none")

else : 
    Number = len(re.findall(re.escape(sys.argv[1]), sys.argv[2]))
    if Number == 0: 
        print("none")
    else :
        print(Number)
 
