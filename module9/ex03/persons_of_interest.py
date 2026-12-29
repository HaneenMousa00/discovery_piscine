#!/usr/bin/env python3

def famous_births(scientists):
    def get_birth_year(scientists):
        year_as_text = scientists["date_of_birth"]
        year_in_int = int(year_as_text)
        return (year_in_int)

    all_scientists = scientists.values()
    sorted_scientists = sorted(all_scientists, key=get_birth_year)
    for scientist in sorted_scientists:
        name = scientist["name"]
        year = scientist["date_of_birth"]
        print(f"{name} is a great scientist born in {year}.")


women_scientists = {
    "ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
    "cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
    "lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
    "grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}

famous_births(women_scientists)
