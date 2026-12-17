

def calculate_average(score_list):
	total = 0
	if len(score_list) != 0:
		for score in score_list:
			total += score

		avg = total / len(score_list)
		return avg
	else:
		return -1


def get_grade(average_score):
	if average_score >= 90:
		return "A"
	elif average_score >= 80:
		return "B"
	elif average_score >= 70:
		return "C"
	else:
		return "F"


# Main Program
scores = [50, 100, 100]
final_average = calculate_average(scores)

if final_average != -1:
	print("The final average is: ", final_average)
	print("The Letter Grade is: " + get_grade(final_average))
else:
	print('Empty list')
