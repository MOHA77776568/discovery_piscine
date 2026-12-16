#!/usr/bin/env python3
import sys




def enlarge(value):
                   number_of_missing = 8-len(value)
                   print(value,end="")
                   print("Z"*number_of_missing)



def shrink (value):
            for i in range(0,8):
                print(value[i],end='')
            print()




if len(sys.argv) == 1:
    print("none")

else:

    for i in sys.argv[1:]:
       
       if len(i) > 8:
           shrink (i)

       elif len(i) == 8 :
           print(i)

       else:
           enlarge(i)        
    
    



    




    
