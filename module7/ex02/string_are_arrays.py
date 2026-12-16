#!/usr/bin/env python3

import sys

if len(sys.argv) != 2 :
    print("none")
else :
    number_of_z_counted = sys.argv[1].count("z")
    if number_of_z_counted == 0:
        print("none")
    else :
        print("z"*number_of_z_counted)

