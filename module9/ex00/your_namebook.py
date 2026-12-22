#!/usr/bin/env python3

def array_of_names(dictionary):
    array = []
    for first_name, last_name in dictionary.items():
        full_name = f"{first_name.capitalize()} {last_name.capitalize()}"
        array.append(full_name)
    return(array)

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))
