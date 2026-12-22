#!/usr/bin/env python3


def find_the_redheads(dictionary):
    def isred(key):
        return (dictionary[key] == "red")
    result = list(filter(isred, dictionary.keys()))
    return (result)

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(dupont_family))

