def chordList(numOfNotes,intervalTupleList,intervalSum,listOfIntervals):
	print(len(listOfIntervals)*"\t",listOfIntervals)
	if intervalSum<=12:
		for i in range(1,14-numOfNotes):
			# if intervalSum>12:
			# 	print(len(listOfIntervals)*"\t"+"Break! intervalSum:",intervalSum)
			# 	break
			if len(listOfIntervals)==numOfNotes and intervalSum==12:
				#Check to see if the newly found tupleOfIntervals is a circular permutation of a tuple already found in intervalTupleList
				for j in intervalTupleList:
					alreadyInList = False
					for k in range(len(listOfIntervals)):
						if j==tuple(listOfIntervals):
							alreadyInList = True
							break
						listOfIntervals.insert(0,listOfIntervals.pop())
					if alreadyInList:
						break
				else:
					intervalTupleList.append(tuple(listOfIntervals))
					print(len(listOfIntervals)*"\t"+"Appended to intervalTupleList!")
			elif len(listOfIntervals)<numOfNotes:
				sumCurrentIntervalsPlusAdditional = sum(listOfIntervals) + i
				if sumCurrentIntervalsPlusAdditional>12:
					print(len(listOfIntervals)*"\t"+"Break! sumCurrentIntervalsPlusAdditional:",sumCurrentIntervalsPlusAdditional)
					break
				listOfIntervalsCopy = listOfIntervals.copy()
				listOfIntervalsCopy.append(i)
				chordList(numOfNotes,intervalTupleList,intervalSum+i,listOfIntervalsCopy)

def getChordList(numOfNotes):
	intervalTupleList = []
	chordList(numOfNotes,intervalTupleList,0,[])
	return intervalTupleList

def scaleCircularPermutations(scale):
	circ_perms = []
	for i1 in range(len(scale)):
		scale.insert(0,scale.pop())
		x = scale.copy()
		if x not in circ_perms:
			circ_perms.append(x)
	return circ_perms

def getNotePositionPerms(scale):
	notePositions = [0]
	position = 0
	for i2 in range(len(scale)-1):
		position += scale[i2]
		notePositions.append(position)
	return scaleCircularPermutations(notePositions)

def findChordsInScale(scale,numOfNotes):
	lenScale = len(scale)
	scaleList = []
	if lenScale > numOfNotes:
		notePositions = getNotePositionPerms(scale)

		for i1 in getChordList(numOfNotes):
			chordsFound = []
			for i2 in notePositions:
				notePosition = i2[0]
				newChord = [notePosition]
				for i3 in i1[:-1]:
					notePosition = (notePosition+i3)%12
					if notePosition not in i2:
						break
					newChord.append(notePosition)
				else:
					for i4 in chordsFound:
						if newChord in scaleCircularPermutations(i4):
							break
					else:
						chordsFound.append(newChord)
			amountFound = len(chordsFound)
			if amountFound>0:
				scaleList.append((i1,amountFound))
		return scaleList

	elif lenScale < numOfNotes:
		for i1 in getChordList(numOfNotes):
			chordsFound = []
			for i2 in getNotePositionPerms(list(i1)):
				notePosition = i2[0]
				newChord = [notePosition]
				for i3 in scale[:-1]:
					notePosition = (notePosition+i3)%12
					if notePosition not in i2:
						break
					newChord.append(notePosition)
				else:
					for i4 in chordsFound:
						if newChord in scaleCircularPermutations(i4):
							break
					else:
						chordsFound.append(newChord)
			amountFound = len(chordsFound)
			if amountFound>0:
				scaleList.append((i1,amountFound))
		return scaleList


# chordList = getChordList(6)

length = 5
_chordList = findChordsInScale([2, 2, 1, 2, 2, 2, 1],length)
_chordList.sort(key=lambda x: x[1])
# SomeChordList = getChordList(5)
for i in _chordList:
	# if i not in [x[0] for x in _chordList]:
		print(i)
print("Number of types of chords available:",len(_chordList),"Total number of chords of length",length,"in the scale:",sum([x[1] for x in _chordList]))

# L = [x for x in getChordList(5) if not x[0]==1 or not x[1]==1]
# for i in L:
# 	print(i)
# print(len(L))

# for i in getChordList(3):
# 	print(i)