#!/usr/bin/env python3

Original_list = [2, 8, 9, 48, 8, 22, -12, 2]

New_list = []
for i in Original_list :
    if i > 5 :
        New_list.append(i+2)


print(Original_list)
print(set(New_list))



