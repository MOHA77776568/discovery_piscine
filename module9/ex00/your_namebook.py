#!/usr/bin/env python3

def array_of_names(values):
    list_of_concat_names = []


    for key, value in values.items():
        list_of_concat_names.append(key.capitalize()+" "+ value.capitalize())
    return list_of_concat_names 









persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))
