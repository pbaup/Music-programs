#Create an empty list
intervalTupleList = []

#Fill up the list with tuples
#Ex. (1,1,1,1,1,1,6)
# MaxIntervalWidth = 13 - noi
for i1 in range(1,7):
	for i2 in range(1,7):
		for i3 in range(1,7):
			for i4 in range(1,7):
				for i5 in range(1,7):
					for i6 in range(1,7):
						for i7 in range(1,7):
							intervalSum = i1 + i2 + i3 + i4 + i5 + i6 + i7
							if intervalSum == 12:
								newTuple = (i1,i2,i3,i4,i5,i6,i7)
								intervalTupleList.append(newTuple)

#Remove all circular permutations
currentIndex = 0
while currentIndex < len(intervalTupleList):

	currentElem = currentIndex + 1
	while currentElem < len(intervalTupleList):
		flag = False
		for pos in range(0,7):
			tuplePerm = (intervalTupleList[currentElem][(0+pos)%7],intervalTupleList[currentElem][(1+pos)%7],intervalTupleList[currentElem][(2+pos)%7],intervalTupleList[currentElem][(3+pos)%7],intervalTupleList[currentElem][(4+pos)%7],intervalTupleList[currentElem][(5+pos)%7],intervalTupleList[currentElem][(6+pos)%7])
			if tuplePerm == intervalTupleList[currentIndex]:
				intervalTupleList.pop(currentElem)
				flag = True
				break
		if flag:
			continue
		currentElem += 1
	currentIndex += 1

#Print the list containing tuples with no circular permutations
for t in range(0,len(intervalTupleList)):
	scaleList = [intervalTupleList[t]]
	for u in range(1,7):
		newTuple = (intervalTupleList[t][(0+u)%7],intervalTupleList[t][(1+u)%7],intervalTupleList[t][(2+u)%7],intervalTupleList[t][(3+u)%7],intervalTupleList[t][(4+u)%7],intervalTupleList[t][(5+u)%7],intervalTupleList[t][(6+u)%7])
		if newTuple not in scaleList:
			scaleList.append(newTuple)
	for v in range(0,len(scaleList)):
		if v == 0:
			print(scaleList[v])
		else:
			print('\t',scaleList[v])
print(len(intervalTupleList))