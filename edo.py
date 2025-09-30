# ratio=float(input("Enter a ratio to approximate: "))
ratio = 1.5

ratios2approx = [3/2,5/3]

edo = 14
# ((1.5-2**(7/12))**2)**0.5
minRatios = []
for r in ratios2approx:
	minimum=1
	for i in range(edo):
		closeness=((r-2**((i+1)/edo))**2)**0.5
		if closeness<minimum:
			minimum=closeness
	minRatios.append(minimum)
print(minRatios)

flag=True
while flag:
	edo += 1

	newRatios = []
	for r in ratios2approx:
		newMin = 1
		for i in range(edo):
			closeness=((r-2**((i+1)/edo))**2)**0.5
			if closeness<newMin:
				newMin=closeness
		newRatios.append(newMin)
	print(newRatios)

	print("EDO: %d"%edo)
	for i in range(len(ratios2approx)):
		print("Comparison loop[%d]"%(i))
		if newRatios[i]>=minRatios[i]:
			break
	else:
			flag=False
	# if edo==29:
	# 	flag=False
print(edo)	