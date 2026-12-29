#!/usr/bin/env python3

def find_the_redheads(family):
    def is_red(name):
        if (family[name] == "red"):
            return (True)
        return (False)

    result = filter(is_red, family.keys())
    return (list(result))


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))
