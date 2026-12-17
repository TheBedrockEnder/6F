import bisect


def emailCreator():
	FN, LN, YR = input("First name"), input("Last name"), input("Year")
	return(f"{YR[2:4], FN, ".", LN[0]}")


def calc(firstNum, operation, secondNum):
# short for calculator by the way, just using slang
	try:
		if operation == "+":
			return(firstNum + secondNum)
		elif operation == "-":
			return(firstNum - secondNum)
		elif operation == "*":
			return(firstNum * secondNum)
		elif operation == "/":
			return(firstNum / secondNum)
		else:
			return("I didn't understad. Please use one of the 4 operations")
	except ZeroDivisionError:
		return("learn maths")

def IDGen(usrList):
	i = list(range(len(usrList)))
	usrIDs = list(i)
	return(usrIDs)

def binarySearch(searchList, searchVal):
	x = bisect.bisect_left(searchList, searchVal)
	if x != len(searchList) and searchList[x] == searchVal:
		return x
	else:
		return -1

choice = input("Which to run?")

match choice:
	case "1":
		print(emailCreator())
	case "2":
		in1 = int(input('Enter your first number'))
		in2 = input('What operation? (+, -, *, /)')
		in3 = int(input('Enter your second number'))
		print(calc(in1, in2, in3))
	case "3":
		users = [["Jhon", "Smith", 2020], ["Amy", 'Tees', 2026], ['Jhon', 'Smith', 2020]]
		print(IDGen(users))
	case '4':
		tmplist = [1,2,4,10,12,18,40]
		usrin = int(input('Which number to find?'))
		if binarySearch(tmplist, usrin) != -1:
			print(binarySearch(tmplist, usrin))
		else:
			print('Not in the list')
