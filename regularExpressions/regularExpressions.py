import re
problem1 = r'^-?\d+(\.\d+)?$'

problem2 = r'(^\w)+((\.)?\w+)*@\w+(\.\w+)+'
problem2b = r'^(\w+)(\.)?\w+@'
problem3 = r'(\d||\d{2})([-\./])(\d||\d{2})\2(\d{2}||\d{4})'

def problem4(text):
    # match = re.search(r"^=\"([^\'\"\n])*",text)
    # match2 = re.search(r"^\b([^\'\"\n])*",text)
    pattern1 = r"\bnote *= *\""
    findEqualQuote = re.search(pattern1,text)
    if findEqualQuote:
        #assuming there is only one ="
        parts = re.split(pattern1,text)
        hasEndQuote = parts[1].find("\"")
        if hasEndQuote != -1:
            inQuotes = re.search(r"([^\'\"\n])*",parts[1])
            answer =inQuotes.group()
        else:
            answer = None
    else:
        answer = None
    return answer

