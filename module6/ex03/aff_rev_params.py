#!/usr/bin/env python3
import sys

if (len(sys.argv) < 3):
	print("none")
else:
	params = sys.argv[1:]
	params.reverse()
	for str in params:
		print(str)
