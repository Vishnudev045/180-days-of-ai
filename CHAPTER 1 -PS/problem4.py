# Author: Vishnu | Day 3
# Problem 5: print contents of a directory

import os                  # built-in module, no pip needed
files = os.listdir(".")    # "." = current folder, returns a list
print(files)               # show the list 