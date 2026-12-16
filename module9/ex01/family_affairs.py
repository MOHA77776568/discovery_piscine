#!/usr/bin/env python3


def find_the_redheads(value):
    
    return list(filter(lambda i: value[i] == "red",value))









dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(dupont_family))

