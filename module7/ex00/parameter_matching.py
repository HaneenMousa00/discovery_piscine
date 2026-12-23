#!/usr/bin/env python3

import sys

if (len(sys.argv) != 2):
	print("none")
else:
	keyword = sys.argv[1]
	u_word =input("What was the parameter? ")
	if keyword != u_word:
		print("Nope, sorry...")
	else:
		print("Good job!")
