# Create an empty list
intervalTupleList = []

# Fill up the list with tuples
for i1 in range(1,10):
	for i2 in range(1,10):
		for i3 in range(1,10):
			for i4 in range(1,10):
				intervalSum = i1 + i2 + i3 + i4
				if intervalSum == 12:
					newTuple = (i1,i2,i3,i4)
					intervalTupleList.append(newTuple)
					# print("({},{},{},{})".format(i1,i2,i3,i4))

# Remove all circular permutations
currentIndex = 0
while currentIndex < len(intervalTupleList):
	print("Current tuple:",intervalTupleList[currentIndex],"Index:",currentIndex)

	# for currentElem in range(currentIndex+1,len(intervalTupleList)):
	currentElem = currentIndex+1
	while currentElem < len(intervalTupleList):
		print("index:",currentElem)
		flag = False
		for pos in range(0,4):
			tuplePerm = (intervalTupleList[currentElem][(0+pos)%4],intervalTupleList[currentElem][(1+pos)%4],intervalTupleList[currentElem][(2+pos)%4],intervalTupleList[currentElem][(3+pos)%4])
			print(tuplePerm)
			if tuplePerm == intervalTupleList[currentIndex]:
				print("SAME TUPLE")
				intervalTupleList.pop(currentElem)
				flag = True
				break
		if flag:
			continue
		currentElem += 1

	currentIndex += 1

#Print the list containing tuples with no circular permutations
for t in range(0,len(intervalTupleList)):
	print(intervalTupleList[t])
	for u in range(1,4):
		newTuple = (intervalTupleList[t][(0+u)%4],intervalTupleList[t][(1+u)%4],intervalTupleList[t][(2+u)%4],intervalTupleList[t][(3+u)%4])
		if newTuple != intervalTupleList[t]:
			print("\t",newTuple)
print(len(intervalTupleList))