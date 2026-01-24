#!/usr/bin/python3

# Meant to work on Linux,   fork function of os
# Will NOT work on windows,    


from sys import stdin
import os
import glob
import re

def use_cd(parts):
    input = parts
    if len(input) !=2:
        print("cd: wrong number of arguments")
    else:
        dir = input[1]
        try:
            os.chdir(dir)
        except FileNotFoundError:
            print(f"cd: {dir}: no such directory")
    return

def use_glob(parts):
    pattern = parts[1]
    matches = glob.glob(pattern)
    print("Found", len(matches),"matches:")
    for match in matches:
        print(match)
    return
#assume if there is a [ there is a ]


def check_for_wildcards(parts):
    words = parts
    args =[]
#    wildcards = ['*', '?','[']
    for word in words:

        has_wildcards = bool(re.search(r'[\*\?\[]',word))
        if has_wildcards == True:
                matches = glob.glob(word)
                #If there are matches for the wildcard
                if len(matches) >= 1:
                    for match in matches:
                        args.append(match)
                #If there are no matches for the wildcard
                else:
                    args.append(word)
        #There are no wildcards
        else:
                args.append(word)
    return args


print('HUSH> ', end='', flush=True)
for line in stdin:
    # ...execute the line...
  #  if line is not 'exit':
    unchecked = line.split()
    parts = check_for_wildcards(unchecked)
    if parts[0] == 'exit':
        exit()
    elif parts[0] == 'cd':
        use_cd(parts)
    elif parts[0] == 'glob':
        use_glob(parts)
    else:
        pid = os.fork()
        if pid ==0:
            # I'm the child
            try:
                os.execvp(parts[0], parts)
            except FileNotFoundError:
                print(f"{parts[0]}: command not found")
                exit()
        else:
            os.waitpid(pid,0)
    print('HUSH> ', end='', flush=True)