#!/usr/bin/env python3

import sys

if (len(sys.argv) < 2):
	print("none")
else:
	parameters_num  = len(sys.argv) -1
	print("parameters:", parameters_num)
	for arg in sys.argv[1:]:
		print(arg + ":", len(arg))
