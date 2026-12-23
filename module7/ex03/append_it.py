#!/usr/bin/env python3
import sys

if len(sys.argv) < 2:
    print("none")
else:
    params = sys.argv[1:]
    for word in params:
        if (word.find("ism", len(word) - 3) != -1):
            continue
        new_word = word + "ism"
        print(new_word)