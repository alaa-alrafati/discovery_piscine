#!/usr/bin/env python3

def famous_births(dictionary):
    def get_the_birth(key):    
        return (int(key["date_of_birth"]))        
    orderd = sorted(dictionary.values(), key=get_the_birth)    
    for string in orderd:
        print(f"{string["name"]} is a great scientist born in {string["date_of_birth"]}.")


women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}

famous_births(women_scientists)


