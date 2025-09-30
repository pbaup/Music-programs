import itertools

perms = list(itertools.permutations([0,1,2,3]))

# intervals = [4,2,5,1]
# intervals = [3,4,3,2]
# intervals = [4,3,3,2]
# intervals = [2,4,2,4]
# intervals = [3,4,4,1]
intervals = [2,1,5,4]
voicings = []

# for p in range(0,len(perms)):
# 	print("{}.".format(p+1),perms[p])

for p in perms:
	voicing = [0]
	counter=0
	for fro in p:
		#If you reach the last element, break the loop
		if p.index(fro)==len(p)-1:
			break
		
		to = p[(p.index(fro) + 1)%4]
		while fro!=to:
			counter += intervals[fro]
			fro=(fro+1)%4
		voicing.append(counter)
	voicings.append((*voicing,))

#Sort
def width(t):
	return t[3]
voicings.sort(key=width)

for u in range(0,len(voicings)):
	for w in range(u+1,len(voicings)):
		if voicings[u][3]==voicings[w][3] and voicings[u][2]>voicings[w][2]:
			temp = voicings[u]
			voicings.pop(u)
			voicings.insert(u,voicings[w-1])
			voicings.pop(w)
			voicings.insert(w,temp)

for v in voicings:
	print(v)
print(len(voicings))