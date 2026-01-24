#!/usr/bin/python3

#Ava Kirkland

# lists/array is is suppose to be [] or {}

import sys
# first get the input and seperate by the :,
# based on certain data of the grouping --> throw away the rest of line, or 
#add the first name to a list if there is no real name skip the line and add to number of people

people = []
times = []
#print("Input please:")
for line in sys.stdin:

    if line != '\n':
        parts = line.split(':')
        userId = int(parts[2])
        userGroup = int(parts[3])
        realName = parts[4].split()

# test if the real name is empty or not - if userId is 1000 or less it is a system and not a person
        if userId >= 1000 and len(realName) >=1:
            #Make sure the capitilization is correct

            firstName = realName[0].capitalize()

            #people list is empty
            if not people:
                people.append(firstName)
                times.append(int(1))
            #realName is not in people
            elif firstName not in people:
                people.append(firstName)
                times.append(int(1))
            #realName is in people
            elif firstName in people:
                index = int(people.index(firstName))
                times[index] = times[index] +1

for name in people:
    print(f"{name}: {times[people.index(name)]}")