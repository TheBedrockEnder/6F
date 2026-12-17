class Solution:
	def intToRoman(self, num: int) -> str:
		out = []
		numStr = str(num)
		while numStr != "":
			if len(numStr) == 4:
				for i in range(int(numStr[0])):
					out.append("M")
				numStr = numStr[1:]
			if len(numStr) == 3:
				match numStr[0]:
					case '1' | '2' | '3':
						for i in range(int(numStr[0])):
							out.append('C')
						numStr = numStr[1:]
					case '4':
						out.append('CD')
						numStr = numStr[1:]
					case '5':
						out.append('D')
						numStr = numStr[1:]
					case '6' | '7' | '8':
						out.append('D')
						for i in range(int(numStr[0])-5):
							out.append('C')
						numStr = numStr[1:]
					case '9':
						out.append('CM')
						numStr = numStr[1:]
					case '0':
						numStr = numStr[1:]
			if len(numStr) == 2:
				match numStr[0]:
					case '1' | '2' | '3':
						for i in range(int(numStr[0])):
							out.append('X')
						numStr = numStr[1:]
					case '4':
						out.append('XL')
						numStr = numStr[1:]
					case '5':
						out.append('L')
						numStr = numStr[1:]
					case '6' | '7' | '8':
						out.append('L')
						for i in range(int(numStr[0])-5):
							out.append('X')
						numStr = numStr[1:]
					case '9':
						out.append('XC')
						numStr = numStr[1:]
					case '0':
						numStr = numStr[1:]
			if len(numStr) == 1:
				match numStr[0]:
					case '1' | '2' | '3':
						for i in range(int(numStr[0])):
							out.append('I')
						numStr = numStr[1:]
					case '4':
						out.append('IV')
						numStr = numStr[1:]
					case '5':
						out.append('V')
						numStr = numStr[1:]
					case '6' | '7' | '8':
						out.append('V')
						for i in range(int(numStr[0])-5):
							out.append('I')
						numStr = numStr[1:]
					case '9':
						out.append('IX')
						numStr = numStr[1:]
					case '0':
						numStr = numStr[1:]
		return "".join(out)

#ew
