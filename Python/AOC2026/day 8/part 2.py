# step n, pos k -> n is about root 2k
import math

seed = "nhvfdcbj"
start = 100000000001241
length = 16

def getNumber(seed, position):
	while position >= len(seed):
		# repeat until into the original string of seed
		k = position - len(seed)


		n = (math.isqrt(8 * k + 1) + 1) // 2
		# this finds what step made the number, i don't really get how
		# but I wrote the maths down on paper and it seems to work so sure
		originStep = len(seed) + n * (n-1) // 2
		posistionDiff = position - originStep

		position = (2 * n - 2) - posistionDiff
		#reverse do [n-1 : 2*n-1]

	return seed[position]
	# return the letter, one at a time

answer = ""
for i in range(length):
	#do for each char in the final output
	answer += getNumber(seed, start-1 + i)

print(answer)
