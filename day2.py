from itertools import cycle, islice

with open("day2 input.txt") as data:
    dataList = list(data.read().strip())

print(dataList)

def getDist(codeLetter, pathLetter):
    if pathLetter == "r":
        if codeLetter == "r":
            distance = 6
        elif codeLetter == "o":
            distance = 1
        elif codeLetter == "y":
            distance = 2
        elif codeLetter == "g":
            distance = 3
        elif codeLetter == "b":
            distance = 4
        elif codeLetter == "v":
            distance = 5
    elif pathLetter == "o":
        if codeLetter == "o":
            distance = 6
        elif codeLetter == "y":
            distance = 1
        elif codeLetter == "g":
            distance = 2
        elif codeLetter == "b":
            distance = 3
        elif codeLetter == "v":
            distance = 4
        elif codeLetter == "r":
            distance = 5
    elif pathLetter == "y":
        if codeLetter == "y":
            distance = 6
        elif codeLetter == "g":
            distance = 1
        elif codeLetter == "b":
            distance = 2
        elif codeLetter == "v":
            distance = 3
        elif codeLetter == "r":
            distance = 4
        elif codeLetter == "o":
            distance = 5
    elif pathLetter == "g":
        if codeLetter == "g":
            distance = 6
        elif codeLetter == "b":
            distance = 1
        elif codeLetter == "v":
            distance = 2
        elif codeLetter == "r":
            distance = 3
        elif codeLetter == "o":
            distance = 4
        elif codeLetter == "y":
            distance = 5
    elif pathLetter == "b":
        if codeLetter == "b":
            distance = 6
        elif codeLetter == "v":
            distance = 1
        elif codeLetter == "r":
            distance = 2
        elif codeLetter == "o":
            distance = 3
        elif codeLetter == "y":
            distance = 4
        elif codeLetter == "g":
            distance = 5
    elif pathLetter == "v":
        if codeLetter == "v":
            distance = 6
        elif codeLetter == "r":
            distance = 1
        elif codeLetter == "o":
            distance = 2
        elif codeLetter == "y":
            distance = 3
        elif codeLetter == "g":
            distance = 4
        elif codeLetter == "b":
            distance = 5
    return distance
        
path = ["r", "o", "y", "g", "b", "v"]

totalPath = path * 8000

#print(totalPath)

totalDist = 0
counter = 0

#dataList = list("obbvb")

for letter in dataList:
    codeLetter = dataList[counter]
    pathLetter = totalPath[totalDist]
    distance = getDist(codeLetter, pathLetter)
    print(distance, totalDist, codeLetter, pathLetter, counter)
    totalDist += distance
    counter += 1

print(totalDist)
print(counter)