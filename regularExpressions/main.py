import regularExpressions
import re

# This file will not be graded

# You can write your own tests here and run them if desired

print("Testing problem 4:")

line = input()
while(line != 'q'):
    output = regularExpressions.problem4(line)
    print(output)
    #print(re.fullmatch(hw.problem3, line))
    line = input()
