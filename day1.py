from collections import Counter
data = open("day1 input.txt", "r")

def mostFrequent(dataList):
    freq = Counter(dataList)
    return freq.most_common(3)


dataList = []

lines = 0

for line in data:
    dataList.append(int(line))

freq = Counter(dataList)

reorderedList = []

for item, count in freq.most_common():
    reorderedList.extend([item] * count)

print(mostFrequent(dataList))
print(reorderedList)