from fractions import Fraction

x = int(input("Enter a number: "))
ratios = []

for i in range(2,x+1):
	for j in range(2,i):
		if i%j!=0:
			if j/(i*1.0) not in ratios:
				ratios.append(j/(i*1.0))
			if i/(j*1.0) not in ratios:
				ratios.append(i/(j*1.0))
			ratios.sort()
for i in ratios:
	ratios[ratios.index(i)] = str(Fraction(i).limit_denominator())
print(ratios)
print(len(ratios))

