#!/usr/bin/env python3

def array_of_names(persons):
    result = []
    for first in persons:
        last = persons[first]
        first = first.capitalize()
        last = last.capitalize()
        result.append(first + " " + last)
    return (result)

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))
