#!/usr/bin/env python3
num = 0
while (num < 11):
	print("Table of", num, end=": ")
	mult = 0
	while (mult < 11):
		if (mult == 10):
			print(num * mult)
		else:
			print(num * mult, end=" ")
		mult += 1
	num += 1