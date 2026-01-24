#!/usr/bin/python3
import argparse
from genericpath import exists, isdir, isfile
import sys
import os
import shutil
import re
import glob


def findHighest(copies):
    maxFile = copies[0]
    for file in copies:
        
        if file > maxFile:
            maxFile = file
    numPart = re.search(r'(\d+$)',maxFile)
    num = numPart[1]
    return num
# if orginial file has been updated since last version control, needs to update version control
def isUpdateNeeded(historyFile, path):
    needUpdate = False
    if(os.path.getctime(historyFile) < os.path.getmtime(path)):
        needUpdate = True
    return needUpdate


def checkIfSecret(entry):
    startOfFile = re.search(r'(^\.)', entry)
    if startOfFile == None:
        return False
    return True

def checkMakeVersionFolder(directoryPath):
    versionPath = os.path.join(directoryPath,".versions")
    if not isdir(versionPath):
        os.mkdir(versionPath)

def versionFile(filePath,r,v,l):

    directoryF = os.path.dirname(filePath)
    fileName = os.path.basename(filePath)
    checkMakeVersionFolder(directoryF)
    versionDir = os.path.join(directoryF,".versions")
    copies = glob.glob(versionDir+"/"+fileName + ".v*")
    if not copies:
        vFile = os.path.join(versionDir, fileName +".v1")
        shutil.copy(filePath,vFile)
        if v:
            print(f"making version 1 of {filePath}")
    else:
        #find largest copy number and up that if it needs to be updated

        largestNum = findHighest(copies)

                
        historyFile = os.path.join(versionDir, fileName +".v" + largestNum)
        doUpdate = isUpdateNeeded(historyFile, filePath)
        if doUpdate:
            newNum = str(int(largestNum) +1)
            vFile = os.path.join(versionDir, fileName +".v" + newNum)
            shutil.copy(filePath,vFile)
            if v:
                print(f"making version {newNum} of {filePath}")
        elif v:
            print(f"omitting unchanged {filePath}")
        copies.sort(reverse=True)
        if l != None and len(copies) >= l:

            for i in copies:
                if copies.index(i) +1 >= l: 
                    os.remove(i)




def iterateDirectory(directoryPath, r = False, v = False, l = False):
    allEntries = os.listdir(directoryPath)

    #assumes that is at the directory

#now that a version file is present, check if it has the file, if does it need update , if not leave alone

    if allEntries:
        # entry is broken up as files or paths
        for entry in allEntries: 
            isSecret = checkIfSecret(entry)
            if not isSecret:
                path = os.path.join(directoryPath, entry)
                if isfile(path):
                    #assume that the only option for wild cards is numbers
                    versionFile(path,r,v,l)
                elif isdir(path):
                    if r:
                        iterateDirectory(path,r,v,l)


#create parse object

parser = argparse.ArgumentParser("svs.py" ,
description="Creates multiple versions of a file.",epilog ="Versions are stored in a subdirectory of the directory that contains the file. The subdirectory is named \".versions\" and is created if it does not already exist. Versions have the same name as the original file but with the extension \".v\" followed by the version number. New versions of a file are created only if the last-modified timestamp of the file is more recent than that of the last backup.")


#Adding flag like parameters
parser.add_argument('-r', '--recursive',action="store_true",help="recurse on any subdirectories encountered")
parser.add_argument("-v","--verbose",action="store_true", help="report versions made and any omissions")
#Adding parameter like flag that needs a value
#assuming will receive a positive int value
parser.add_argument("-l","--limit",type=int, help="limit number of versions stored to LIMIT most recent")
#add positional arguement of the path
parser.add_argument("path",nargs="*", help ="files/directories to make a new version of")

#Parse the  command line

arguements = parser.parse_args()
rFlag = arguements.recursive
vFlag = arguements.verbose
lFlag = arguements.limit


exist = []
noExist = []
limitPrevious = False
for arg in sys.argv:
    isFlag = re.search(r"^-",arg)
    if isFlag != None:
        isLimit = re.search(r"l",arg)
        if isLimit != None:
            limitPrevious = True
    elif exists(arg) and arg != "":
        exist.append(arg)
    elif isFlag == None and not limitPrevious:
        noExist.append(arg)
    elif limitPrevious:
        limitPrevious = False
    else:
        noExist.append(arg)
        print(f"svs:{arg}: no such file or directory")

#Iterate throu working directory, possible other directories, version of the file

if len(exist) >=1:
    for entry in exist:
        if len(exist) == 1 or entry ==".":
    
            currentDirectory = os.getcwd()
            if currentDirectory:
                iterateDirectory(currentDirectory,rFlag,vFlag,lFlag)
        elif isdir(entry) and rFlag:
            directory = os.path.dirname(entry)
            iterateDirectory(directory,rFlag,vFlag,lFlag)
        elif isdir(entry) and vFlag:
            print("omitting directory " + entry)
        elif isfile(entry):
            filePath = os.path.abspath(entry)
            versionFile(filePath,rFlag,vFlag,lFlag)