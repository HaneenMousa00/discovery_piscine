#!/usr/bin/env python3

import sys

if (len(sys.argv) != 3):
	print("none")
else:
	keyword = sys.argv[1]
	str = sys.argv[2]
	if (keyword == ""):
		print("none")
	else:
		count = str.count(keyword)
		if (count == 0):
			print("none")
		else:
			print(count)
