import sys

sys.setrecursionlimit(42069)

exampleInput = ["9", "*9", "/2", "1->9", "oct", "bksp"]
actualInput = ["*9", "oct", "1->9", "bksp", "/2", "9", "0->6", "4", "*5"]

def pushButton(currentDisplay, buttonPushed):
	currentDisplayString = str(currentDisplay)

	if len(buttonPushed) == 1:
		return(int(currentDisplayString + buttonPushed))
	elif buttonPushed[0] == "*":
		return(currentDisplay * int(buttonPushed[1]))
	elif buttonPushed[0] == "/":
		return(currentDisplay // int(buttonPushed[1]))
	elif buttonPushed == "oct":
		return(int(oct(currentDisplay)[2:]))
	elif buttonPushed == "bksp":
		if len(currentDisplayString) <= 1:
			return 0
		else:
			return(int(currentDisplayString[:-1]))
	else:
		return(int(currentDisplayString.replace(buttonPushed[0], buttonPushed[3])))


def pushAllButtons(currentDisplay, buttonList, seenNumbers, numberOfPresses):
	childNumbers = set()
	for button in buttonList:
		newDisplay = pushButton(currentDisplay, button)
		if newDisplay < 10000:
			childNumbers.add(newDisplay)

	for newNumber in childNumbers:
		if newNumber not in seenNumbers:
			seenNumbers.add(newNumber)
			pushAllButtons(newNumber, buttonList, seenNumbers, numberOfPresses)



foundNumbers = set()

pushAllButtons(0, actualInput, foundNumbers, 3)

print(sum(foundNumbers))

"""""
print(pushButton(421, "2->4"))
print(pushButton(10, "oct"))
print(pushButton(6, "9"))
"""""
