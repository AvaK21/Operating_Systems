#!/usr/bin/python3

#Meant for a linux machine


# takes the input of netstat -anpt, and determine
#characteristics

#values to care abt firstword, length 7 words of the line, 
# local address adn foreign address, listen
# if is a ephemeral - count
# if non ephemeral other info
# all that are not listen
# count the process owned by you
#format of out is important

import sys
import re
import subprocess



def display(externalServices,internalServices, application,userApplication, connections,userConnection):
    uApplication = False
    uConnection = False
    if(userApplication >= 1):
        uApplication = True
    if(userConnection >= 1):
        uConnection = True
    print(f"{len(externalServices)} external services:")
    for item in externalServices:
        print(f"- {item}")
    print(f"{len(internalServices)} internal services:")
    for item in internalServices:
        print(f" - {item}")
    if uApplication:
        print(f'{application} user programs listening ({userApplication} mine)')
    else:
         print(f'{application} user programs listening') 
    if uConnection:      
        print(f'{connections} ongoing connections ({userConnection} mine)')
    else:
        print(f'{connections} ongoing connections ')






address = r'(^\S+):(\d+)$'
ephemeralInt = 32768
areEphemeral = 0
listEphemeral = []
internal = []
external = []
inUsePort = 0
userInternal = 0
userExternal = 0
userOwnedPort = 0
userOwnedProgram =0 
listening = 0


userProgram = 0
result = subprocess.run(['netstat','-anpt'],capture_output=True, text =True)


lines = result.stdout.split('\n')

for line in lines:
    if line != '\n' and len:
        parts = line.split()
        if(len(parts) == 7):
            if (parts[0] == 'tcp' or parts[0] == 'tcp6'):
                localAddress = re.search(address,parts[3]) 
                foreignAddress = re.search(address,parts[4])

                #address are not None
                if localAddress: 

                    #It is now validated that this line is valid format of input
                    host = localAddress[1]
                    port = localAddress[2]
                    pid = parts[6]

                    if parts[5] == 'LISTEN':

                        if int(port) >= int(ephemeralInt):
                            # are emphemeral
                            areEphemeral += +1


                            if pid != '-':
                                userOwnedProgram = int(userOwnedProgram) +1
                        elif host == "127.0.0.1" or host == "::1":
                            if int(port) not in internal:
                                internal.append(int(port))

                        else:
                            if int(port) not in external:
                                external.append(int(port))

    
                    else:
                        inUsePort = int(inUsePort) +1
                        if pid != '-':
                            userOwnedPort = int(userOwnedPort) +1

sortedExternal= sorted(external)
sortedInternal = sorted(internal)
display(sortedExternal,sortedInternal,areEphemeral,userOwnedProgram,inUsePort,userOwnedPort)